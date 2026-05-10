import numpy as np
from numba import cuda
import math
from numba.cuda.random import create_xoroshiro128p_states, xoroshiro128p_normal_float32

@cuda.jit
def probabilistic_simulation_kernel(rng_states, base_prob, out_states):
    idx = cuda.grid(1)
    if idx < out_states.size:
        # Quantum-inspired probabilistic simulation using N(base_prob, 0.15^2)
        u = xoroshiro128p_normal_float32(rng_states, idx)
        val = base_prob + u * 0.15
        
        # Bounding the states 0-1
        if val > 1.0:
            val = 1.0
        elif val < 0.0:
            val = 0.0
            
        out_states[idx] = val

class ProbabilisticEngine:
    def __init__(self):
        self.num_simulations = 10000
        
        try:
            self.cuda_available = cuda.is_available()
        except:
            self.cuda_available = False
            
        if self.cuda_available:
            self.threads_per_block = 256
            self.blocks_per_grid = math.ceil(self.num_simulations / self.threads_per_block)
            self.rng_states = create_xoroshiro128p_states(self.threads_per_block * self.blocks_per_grid, seed=1)
            self.d_out_states = cuda.device_array(self.num_simulations, dtype=np.float32)

    def simulate(self, base_probability: float) -> float:
        if self.cuda_available:
            probabilistic_simulation_kernel[self.blocks_per_grid, self.threads_per_block](
                self.rng_states, base_probability, self.d_out_states
            )
            # Fetch directly from device array
            states = self.d_out_states.copy_to_host()
            expected_state = np.mean(states)
            best_case = np.percentile(states, 90)
            return float(0.8 * expected_state + 0.2 * best_case)
        else:
            # CPU Fallback
            states = np.random.normal(loc=base_probability, scale=0.15, size=self.num_simulations)
            states = np.clip(states, 0.0, 1.0)
            
            expected_state = np.mean(states)
            best_case = np.percentile(states, 90)
            
            return float(0.8 * expected_state + 0.2 * best_case)

prob_engine = ProbabilisticEngine()
