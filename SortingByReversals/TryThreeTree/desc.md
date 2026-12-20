# TryThreeTree

Note: Logic by me, code by AI. Hard to explain, but hey, it works.  
Below description by AI, because my energy is almost zero.

1. Shrink the Active Window (get_bounds)
   Skip elements already in their final sorted positions at the left (1, 2, ...) and right (..., n-1, n) ends, narrowing the problem to the unsorted range [l..r].

2. Generate 3 Candidate Moves (step_once)
   Generate one candidate reversal from each of three branches:
   - Branch 0 (Max Block): Find the contiguous strip containing the maximum element in [l..r], and reverse it toward the right end r at the index that maximizes the O(1) boundary adjacency gain (calc_gain).
   - Branch 1 (Min Block): Find the contiguous strip containing the minimum element in [l..r], and reverse it toward the left end l at the index that maximizes boundary adjacency gain.
   - Branch 2 (Middle Merge): Use an O(n) position lookup table (pos) to find interior strip boundaries that can connect with an adjacent value (+1 or -1), selecting the move that forms the largest merged strip with the lowest unfolding cost.

3. 3-Step Lookahead Tree (simulate_tree)
   Explore all 3 branches recursively up to a depth of 3 moves (3 + 9 + 27 trajectories, cached via memo) to evaluate future outcomes instead of relying on a single greedy step.

4. Select & Execute Best Move
   Pick the first move from the trajectory that achieves the fewest total flips, earliest completion bonus, and highest final adjacency score. Repeat until sorted (with a cycle-breaking fallback if all branches revisit a seen state).


## Experiment (Bench 2)
```
============================================================================
 EXPERIMENTAL ALGORITHMICS BENCHMARK SUITE: TryThreeTree (3T)
============================================================================
 - Python Version : 3.15.2
 - OS / Platform  : Windows 11 (AMD64)
 - Random Seed    : 42
============================================================================

[EXP 1] Exact Optimality & Approximation Ratio (n=10, trials=100, OPT avg=5.82)
----------------------------------------------------------------------------
Algorithm            |  Opt Match | Avg Moves | Avg Ratio | Max Ratio |  Avg Time
----------------------------------------------------------------------------
TryThreeTree (3T)    |      92.0% |      5.90 |    1.014x |    1.200x |    2.10ms
KS-1.75 Approx       |      69.0% |      6.15 |    1.059x |    1.400x |    1.16ms
Greedy-2.0 Approx    |      68.0% |      6.16 |    1.061x |    1.400x |    1.08ms
----------------------------------------------------------------------------

[EXP 2] Diverse Input Distributions & Structural Traps (n=30)
----------------------------------------------------------------------------
Distribution           |   3T Moves |    KS-1.75 | Greedy-2.0 |   3T vs KS
----------------------------------------------------------------------------
Uniform_Random (x20)   |      21.70 |      23.10 |      23.30 |      -1.40
Nearly_Sorted (x20)    |       6.00 |       6.15 |       6.45 |      -0.15
Complete_Reverse       |       1.00 |       1.00 |       1.00 |      +0.00
False_Strips           |      14.00 |      14.00 |      14.00 |      +0.00
Reversed_Strips        |      14.00 |      14.00 |      14.00 |      +0.00
Gollan_Chain           |      14.00 |      14.00 |      26.00 |      +0.00
Overlapping_Hurdles    |       3.00 |       3.00 |       5.00 |      +0.00
----------------------------------------------------------------------------

[EXP 3] Empirical Time Scaling Analysis (trials=10 per size)
----------------------------------------------------------------------------
Size (n)   |  Avg Moves |  Avg Time (ms) |  Time Ratio | Empirical O(n^k)
----------------------------------------------------------------------------
10         |       6.10 |           2.19 |           - |                -
20         |      13.60 |          13.13 |       5.98x |        O(n^2.58)
40         |      30.50 |          91.81 |       6.99x |        O(n^2.81)
80         |      66.60 |         699.13 |       7.62x |        O(n^2.93)
160        |     143.10 |        5196.64 |       7.43x |        O(n^2.89)
----------------------------------------------------------------------------
```

## Bench
```
============
 Reversal Sort Benchmark (n=10, trials=100)
============
 - Sort Accuracy   : 100.0% (100/100)
 - Optimal Match   :  92.0% (92/100)
 - Avg Moves (Mine): 5.90
 - Avg Moves (Opt) : 5.82
 - Avg Approx Ratio: 1.014x
 - Max Approx Ratio: 1.200x
============

[Counterexamples (Top 5)]

 #1 Input : [6, 8, 5, 10, 9, 3, 7, 4, 1, 2]
    Mine  : (7 moves) [(3, 9), (1, 7), (2, 6), (0, 5), (3, 4), (0, 3), (0, 2)]
    Opt   : (6 moves) [(2, 6), (4, 5), (4, 9), (1, 7), (0, 5), (0, 2)]

 #2 Input : [9, 1, 6, 3, 8, 5, 4, 10, 2, 7]
    Mine  : (7 moves) [(7, 9), (0, 8), (4, 7), (1, 6), (2, 5), (0, 4), (1, 4)]
    Opt   : (6 moves) [(1, 7), (0, 3), (6, 8), (2, 9), (2, 6), (0, 4)]

 #3 Input : [4, 6, 7, 3, 9, 5, 10, 2, 8, 1]
    Mine  : (7 moves) [(6, 9), (4, 8), (5, 7), (1, 5), (0, 6), (1, 4), (3, 6)]
    Opt   : (6 moves) [(5, 8), (7, 9), (4, 8), (1, 3), (2, 6), (0, 3)]

 #4 Input : [8, 1, 5, 7, 9, 10, 3, 6, 4, 2]
    Mine  : (7 moves) [(4, 7), (6, 9), (0, 7), (3, 4), (3, 6), (0, 3), (1, 2)]
    Opt   : (6 moves) [(2, 6), (3, 9), (5, 6), (2, 3), (0, 7), (0, 6)]

 #5 Input : [10, 9, 5, 2, 4, 8, 6, 3, 1, 7]
    Mine  : (7 moves) [(0, 9), (4, 7), (0, 6), (2, 5), (4, 5), (0, 2), (2, 3)]
    Opt   : (6 moves) [(3, 6), (2, 4), (6, 7), (0, 9), (0, 6), (0, 5)]

============
```
