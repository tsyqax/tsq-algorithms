# GoldenSuperSort
Using golden ratio for sort!  
Below description by AI, because my energy is almost zero.

## Step
1. Initial Boundary Alignment: Compare the middle element (arr[n // 2]) with the leftmost element (arr[0]), swapping them if the middle element is smaller to establish a baseline order before iteration begins.

2. Dual-Pointer State Initialization: Set up two independent index pointers and a stagnation tracker:
   - Sequential Pointer (w_left): Advances linearly step-by-step ((w_left + 1) % n) to ensure every index in the array is systematically visited.
   - Golden-Ratio Pointer (w_mid): Jumps quasi-randomly across the array using multiples of the golden ratio (round((m + 1) * 1.6181) % n), exploiting the low-discrepancy property of phi to cover the index space uniformly without rigid periodic clustering.
   - Stagnation Counter (counter): Tracks consecutive iterations with zero swaps.

3. Directional Inversion Resolution: On each step, skip execution if both pointers collide (w_left == w_mid). Otherwise, evaluate the relative positions and values of the two pointers:
   - If w_mid > w_left and arr[w_left] > arr[w_mid], swap the elements.
   - If w_mid < w_left and arr[w_mid] > arr[w_left], swap the elements.
   Whenever a swap occurs, reset counter to 0 to extend the sorting window.

4. Probabilistic Termination (counter > n * n): Instead of performing an explicit O(N) sortedness scan, terminate the algorithm once more than N^2 consecutive iterations pass without any swaps, operating on the heuristic that a full N^2 window of unswapped quasi-random comparisons indicates convergence.

## Bench
```
=== Sorting Benchmark ===

OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N | Median(ms) |   Min(ms) |   Comparisons | PeakMem(KB) | Empirical O(N^k)
--------------------------------------------------------------------------------
    10 |      0.074 |     0.073 |           215 |        0.0 |                -
   100 |      8.957 |     8.734 |        24,580 |        0.1 |        O(N^2.06)
  1000 |   1108.290 |  1098.951 |     3,013,839 |        0.1 |        O(N^2.09)
  3000 |  11498.291 | 11327.605 |    29,290,927 |        0.0 |        O(N^2.07)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        | Median(ms) |   Min(ms) |   Comparisons | PeakMem(KB)
---------------------------------------------------------------------
Sorted         |      3.629 |     3.506 |        10,002 |        0.0
Reversed       |      9.033 |     8.844 |        25,059 |        0.0
NearlySorted   |      8.966 |     8.932 |        25,381 |        0.0
ManyDups       |      7.309 |     7.268 |        20,575 |        0.0
Sawtooth       |      9.170 |     8.966 |        25,220 |        0.0
```
