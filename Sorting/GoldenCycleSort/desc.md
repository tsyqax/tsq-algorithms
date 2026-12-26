# GoldenCycleSort
GSS + CCS = GCS!!  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N^2) (Best: Ω(N^1.5), Average/Empirical: ≈ O(N^1.54 ~ N^1.78))
- Write Complexity (Assignments): O(N^2) (Worst/Reversed Empirical: ≈ O(N^1.47), Random Empirical: ≈ O(N^1.40 ~ N^1.71), Best: Ω(1))
- Space Complexity: O(1) (In-place)
- Stability: false

## Step
1. Cyclic & Golden-Ratio State Initialization:
   - Initialize the continuous cyclic pointer (i = 0), decay pass counter (no = 0), step tracker (step = 0), and swap flag (swapped = False).
   - Set the partial sweep window size to ranger = int(n * 0.618).

2. Quadratic Golden-Ratio Stride Calculation:
   - On each outer pass, reset swapped = False and compute the decaying span m = (n - no * no * 1.618) * 2.
   - Derive the current comparison stride step = max(1, int(m * 1.6181)).
   - Set the inner loop iteration count limit to n when step == 1, or ranger (0.618N) for larger strides.

3. Continuous Cyclic Directional Sweep:
   - Loop limit times, pairing the current index i with its cyclic offset j = (i + step) % n.
   - Perform directional inversion checks across the circular boundary:
     - If i < j and arr[i] > arr[j], swap them and set swapped = True.
     - If i > j and arr[i] < arr[j], swap them and set swapped = True.
   - Advance i = (i + 1) % n continuously without resetting between outer passes, ensuring uniform coverage across partial sweeps.

4. Final Unit-Stride Convergence Termination:
   - Increment no += 1 after each sweep.
   - Once step decays to 1, continue full N-element cyclic passes until an entire pass completes with swapped == False.

## Bench
```
=== Sorting Benchmark  (gcs_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.016 |           68 |          38 |     0.1 |          - |          -
   100 |      0.652 |        4,088 |       1,944 |     0.0 |  O(N^1.78) |  O(N^1.71)
  1000 |     19.979 |      141,450 |      48,558 |     0.0 |  O(N^1.54) |  O(N^1.40)
 10000 |   1072.014 |    5,668,220 |   1,447,934 |     0.0 |  O(N^1.60) |  O(N^1.47)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.073 |          588 |           0 |     0.0
Reversed       |      0.629 |        4,488 |       2,312 |     0.0
NearlySorted   |      0.485 |        3,888 |         266 |     0.0
ManyDups       |      0.484 |        3,288 |       1,358 |     0.0
Sawtooth       |      0.657 |        4,888 |       1,250 |     0.0
```
