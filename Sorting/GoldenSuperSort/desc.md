# GoldenSuperSort
Using golden ratio for sort!  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N^2) (Best: Ω(N^2), Average/Empirical: ≈ O(N^2))
- Write Complexity (Assignments): O(N log N) (Empirical: ≈ O(N^1.17 ~ N^1.25), Best: Ω(1))
- Space Complexity: O(1) (In-place)
- Stability: false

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
=== Sorting Benchmark (gss_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.075 |          215 |          32 |     0.1 |          - |          -
   100 |      8.825 |       24,580 |         824 |     0.1 |  O(N^2.06) |  O(N^1.41)
  1000 |   1081.066 |    3,013,839 |      14,616 |     0.1 |  O(N^2.09) |  O(N^1.25)
  2000 |   4175.231 |   11,021,243 |      32,832 |     0.0 |  O(N^1.87) |  O(N^1.17)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      3.537 |       10,002 |           0 |     0.0
Reversed       |      8.973 |       25,059 |       1,000 |     0.0
NearlySorted   |      8.998 |       25,381 |         202 |     0.0
ManyDups       |      7.246 |       20,575 |         494 |     0.0
Sawtooth       |      8.811 |       25,220 |         454 |     0.0

```
