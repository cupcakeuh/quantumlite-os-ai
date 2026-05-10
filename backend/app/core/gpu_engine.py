import numpy as np
from numba import cuda, float64
import time
import math

from numba import jit, prange

@cuda.jit('void(float64[:], float64[:])')
def gpu_multi_state_kernel_shared(states_in, out_sum):
    # Using thread indexing as required: i = cuda.grid(1)
    idx = cuda.grid(1)
    
    # Use shared memory as required
    sdata = cuda.shared.array(256, dtype=float64)
    tid = cuda.threadIdx.x
    
    val = 0.0
    if idx < states_in.size:
        # Instead of sequential python loop:
        # for _ in range(100): val = val * 0.995 + 0.005
        # We optimize using explicit derived formula
        c1 = 0.6057704364908271 # 0.995^100
        c2 = 0.3942295635091729 # 1 - 0.995^100
        val = states_in[idx] * c1 + c2
        
    sdata[tid] = val
    cuda.syncthreads()
    
    # Parallel reduction in shared memory
    s = 128
    while s > 0:
        if tid < s:
            sdata[tid] += sdata[tid + s]
        cuda.syncthreads()
        s >>= 1
        
    # Write block sum to global memory
    if tid == 0:
        out_sum[cuda.blockIdx.x] = sdata[0]


@jit(nopython=True, parallel=True)
def fallback_parallel_eval(states_array):
    n = len(states_array)
    result = np.zeros(n)
    c1 = 0.6057704364908271
    c2 = 0.3942295635091729
    for i in prange(n):
        result[i] = states_array[i] * c1 + c2
    return result

class GPUEngine:
    def __init__(self):
        try:
            self.cuda_available = cuda.is_available()
        except:
            self.cuda_available = False

    def accelerate(self, states: np.ndarray) -> tuple[float, float]:
        start = time.time()
        
        if self.cuda_available:
            try:
                # Minimize cpu-gpu transfer overhead by letting numba manage pointers securely
                threads_per_block = 256
                blocks_per_grid = math.ceil(states.size / threads_per_block)
                
                # Device array initialization for batch processing
                d_states_in = cuda.to_device(states)
                d_out_sum = cuda.device_array(blocks_per_grid, dtype=np.float64)
                
                gpu_multi_state_kernel_shared[blocks_per_grid, threads_per_block](d_states_in, d_out_sum)
                
                # Fetch only the block-reduced sum array
                block_sums = d_out_sum.copy_to_host()
                computed_value = float(np.sum(block_sums) / states.size)
            except Exception as e:
                # Fallback on any weird CUDA misconfigurations
                res = fallback_parallel_eval(states)
                computed_value = float(np.mean(res))
        else:
            # Fallback to CPU parallel threads
            res = fallback_parallel_eval(states)
            computed_value = float(np.mean(res))
            
        end = time.time()
        
        return computed_value, (end - start) * 1000.0

gpu_engine = GPUEngine()
