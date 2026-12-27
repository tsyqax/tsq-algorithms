# Stair Angle Sort
Fold the remaining subarray in half!  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N^2) (Best: Ω(N^2), Average/Empirical: ≈ O(N^2.00), Exact: 0.5N(N - 1))
- Write Complexity (Assignments): O(N^2) (Random Empirical: ≈ O(N^1.40 ~ N^1.76), Reversed Empirical: ≈ O(N^1.3), Best: Ω(1))
- Space Complexity: O(1) (In-place)
- Stability: false

## Step
1. Staircase Boundary Advancement:
   - Iterate the sorted boundary index start from 0 to n - 2, locking one finalized minimum element per step like ascending stairs.
   - Set the active working subarray length to curr_len = n - start.

2. Asymmetric Two-Layer Folding:
   - While curr_len > 1, split the active segment into a bottom layer of size bot_len = curr_len // 2 and a top layer of size top_len = curr_len - bot_len so any odd remainder stays safely on the top layer.
   - Align the top layer (start to start + bot_len - 1) directly over the bottom layer (start + top_len to start + top_len + bot_len - 1).

3. Parallel Vertical Comparison & Layer Reduction:
   - Compare and swap each vertically aligned pair (top, bottom) independently without index overlap so that smaller values rise to the top layer.
   - Discard the bottom layer by updating curr_len = top_len and repeat until curr_len == 1, finalizing the minimum value at arr[start].


## Bench
```
=== Sorting Benchmark  (sas_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.010 |           45 |          24 |     0.1 |          - |          -
   100 |      0.461 |        4,950 |         596 |     0.0 |  O(N^2.04) |  O(N^1.40)
  1000 |     38.509 |      499,500 |      24,846 |     0.0 |  O(N^2.00) |  O(N^1.62)
 10000 |   5385.339 |   49,995,000 |   1,415,610 |     0.0 |  O(N^2.00) |  O(N^1.76)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.447 |        4,950 |           0 |     0.0
Reversed       |      0.454 |        4,950 |         408 |     0.0
NearlySorted   |      0.445 |        4,950 |         130 |     0.0
ManyDups       |      0.456 |        4,950 |         282 |     0.0
Sawtooth       |      0.450 |        4,950 |         312 |     0.0
```
