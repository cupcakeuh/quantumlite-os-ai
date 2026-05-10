import time
from numba import jit, prange, cuda
import numpy as np
import math

@cuda.jit('void(int64, boolean[:])')
def gpu_factorize_kernel(n, is_factor):
    idx = cuda.grid(1)
    if idx >= 2 and idx < is_factor.size:
        if n % idx == 0:
            is_factor[idx] = True

@jit(nopython=True, parallel=True)
def parallel_factorize(n, limit):
    # A brute-force parallel trial division for demonstration of parallel search
    is_factor = np.zeros(limit, dtype=np.bool_)
    
    for i in prange(2, limit):
        if n % i == 0:
            is_factor[i] = True
            
    return is_factor

def factorize_number(n: int) -> tuple[list[int], float]:
    start = time.time()
    
    if n <= 3:
        return [n] if n > 1 else [], (time.time() - start) * 1000.0
        
    limit = int(n ** 0.5) + 1
    
    try:
        cuda_available = cuda.is_available()
    except:
        cuda_available = False
        
    if cuda_available:
        threads_per_block = 256
        blocks_per_grid = math.ceil(limit / threads_per_block)
        
        # Batch offloading to GPU using an initialized array
        is_factor_host = np.zeros(limit, dtype=np.bool_)
        d_is_factor = cuda.to_device(is_factor_host)
        
        gpu_factorize_kernel[blocks_per_grid, threads_per_block](n, d_is_factor)
        
        is_factor = d_is_factor.copy_to_host()
    else:
        is_factor = parallel_factorize(n, limit)
    
    factors = []
    for i in range(2, limit):
        if is_factor[i]:
            factors.append(i)
            if i != n // i:
                factors.append(n // i)
            
    factors.sort()
    
    compute_time = (time.time() - start) * 1000.0
    return factors, compute_time
