# PivotDivisionSelection
Using pivot for GA-Selection!  
Below description by AI, because my energy is almost zero.

## Complexity
* Time Complexity (Comparisons): Θ(N) (Best: Ω(N), Average: Θ(N), Worst: O(N))
* Selection/Sampling Complexity: Θ(k) (where k is the target number of selected individuals; typically k = N, yielding Θ(N) overall)
* Space Complexity: O(N) (Auxiliary boolean masks and partitioned index arrays)
* Determinism / Stability: Stochastic (Non-deterministic due to random pivot selection and sampling)

## Step
Note: Feel free to customize the pivot selection rule and the P ratio formula depending on your desired selection pressure.  

1. Pivot Selection & Partition Initialization:
   * Sample pivot candidate(s) uniformly at random from the population of size N:
     * Single-Pivot (PDS): Draw one random index pivot_idx (or two candidates taking the higher-fitness individual in biased variants) and record its fitness pivot_fit.
     * Multi-Pivot (PDS(multi)): Draw two distinct random indices and sort them by fitness into lower (p_low_idx) and upper (p_high_idx) pivots.
   * Create boolean masks excluding the selected pivot index(es) to prevent duplicate self-comparison.
2. Fitness-Based Population Partitioning:
   * Single-Pivot (PDS): Split the remaining N - 1 individuals into two disjoint index arrays: pop_high (fitness > pivot_fit) and pop_low (fitness <= pivot_fit).
   * Multi-Pivot (PDS(multi)): Split the remaining N - 2 individuals into three disjoint index arrays: pop_high (fitness > p_high_fit), pop_mid (p_low_fit < fitness <= p_high_fit), and pop_low (fitness <= p_low_fit).
3. Empty-Partition Guard & Pivot Placement:
   * Assign each pivot index to its adjacent partition with the smaller cardinality to ensure every partition contains at least one valid index and to balance split boundaries:
     * Single-Pivot: Append pivot_idx to pop_low if len(pop_high) > len(pop_low), otherwise append to pop_high.
     * Multi-Pivot: Append p_high_idx to the smaller of pop_high and pop_mid, and p_low_idx to the smaller of pop_low and pop_mid.
4. Adaptive Selection Ratio Calculation (P):
   * Compute dynamic sampling probabilities based on the relative partition sizes (len_h, len_m, len_l) to self-regulate selection pressure and preserve population diversity:
     * Single-Pivot (PDS): Calculate P using a bounded linear or non-linear mapping of the split ratio r = len_h / N (e.g., clipped linear balance or S-curve / biased proportion), allocating floor(k * P) slots to pop_high and the remainder to pop_low.
     * Multi-Pivot (PDS(multi)): Compute square-root damped weights (w_h = 0.72 * sqrt(len_h), w_m = 0.22 * sqrt(len_m), w_l = 0.06 * sqrt(len_l)) and normalize by w_sum to determine sample counts high_num, mid_num, and low_num.
5. Direct-Index Stochastic Sampling & Concatenation:
   * Draw the allocated number of parent indices independently with replacement from each partition via direct uniform integer indexing (partition[rng.integers(0, len(partition), size=num)]).
   * Concatenate the sampled index arrays into a single output array of length k to form the mating pool for the next generation.


## Bench
```
==================================================================================
BENCHMARK CONFIGURATION & ENVIRONMENT
----------------------------------------------------------------------------------
OS / Arch       : Windows 11 (AMD64)
CPU             : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (12 logical cores)
Python / NumPy  : 3.15.2 / 2.5.5
Parameters      : Seed=4300 | N=5000 | Iters=1000 | Trials=30 (max_gen=500)
==================================================================================

Scenario     | Method         |  Time(ms) | Diversity |  Top1(%) |   Takeover(gen)
----------------------------------------------------------------------------------
uniform      | Roulette       |    933.53 |     0.570 |     0.0% |    500.0 ±  0.0
uniform      | Tournament_3   |    335.47 |     0.496 |     0.1% |    43.0 ± 122.1
uniform      | Rank_Linear    |   1012.29 |     0.568 |     0.0% |   128.9 ± 204.7
uniform      | PDS            |    122.30 |     0.580 |     0.1% |   134.4 ± 182.9
uniform      | PDS(multi)     |    130.95 |     0.492 |     0.1% |   119.3 ± 170.4
----------------------------------------------------------------------------------
super_ind    | Roulette       |    551.39 |     0.284 |    66.7% |      2.2 ±  0.4
super_ind    | Tournament_3   |    250.93 |     0.632 |     0.1% |     26.8 ± 87.9
super_ind    | Rank_Linear    |   1343.77 |     0.568 |     0.0% |    80.4 ± 164.6
super_ind    | PDS            |     99.46 |     0.551 |    10.0% |     33.3 ±  5.1
super_ind    | PDS(multi)     |    119.31 |     0.553 |    13.6% |     34.0 ±  8.9
----------------------------------------------------------------------------------
flat         | Roulette       |    939.87 |     0.632 |     0.0% |    500.0 ±  0.0
flat         | Tournament_3   |    380.96 |     0.496 |     0.1% |    43.0 ± 122.1
flat         | Rank_Linear    |    994.61 |     0.568 |     0.0% |   144.9 ± 214.2
flat         | PDS            |    101.85 |     0.580 |     0.1% |   105.4 ± 154.9
flat         | PDS(multi)     |    132.40 |     0.498 |     0.1% |   118.2 ± 170.8
----------------------------------------------------------------------------------
ties         | Roulette       |    935.10 |     0.580 |     0.0% |     69.1 ± 11.5
ties         | Tournament_3   |    458.41 |     0.497 |     0.1% |      4.5 ±  0.5
ties         | Rank_Linear    |    980.32 |     0.568 |     0.0% |      7.0 ±  0.0
ties         | PDS            |     97.36 |     0.576 |     0.0% |     36.0 ±  5.2
ties         | PDS(multi)     |    132.85 |     0.505 |     0.1% |     38.4 ±  8.1
----------------------------------------------------------------------------------
```
