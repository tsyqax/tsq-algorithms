# Ellipsed Orbit Sort
Use Rotate in Oribit for sorting!  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N^2) (Best: Ω(N^2), Average/Empirical: ≈ O(N^2.00), Exact: ≈ 0.5N^2 + N)
- Write Complexity (Assignments): O(N^2) (Random Empirical: ≈ O(N^1.74 ~ N^1.99), Reversed Empirical: ≈ O(N^1.3), Best: Ω(1))
- Space Complexity: O(1) (In-place)
- Stability: false

## Step
1. Dual-Focus Initialization:
   - Determine the focal spacing gap = 1 if n % 2 == 0 else 0 so even-length arrays form two adjacent focal points while odd-length arrays share a single center.
   - Initialize the right focus rm = n // 2 and left focus lm = rm - gap.

2. Asymmetric Orbital Radius Contraction (orbit):
   - Iterate orbit downward from n // 2 to 1 - gap (stopping at 1 for odd n, or 0 for even n).
   - Split the orbital span asymmetrically into left_r = (orbit + 1) // 2 and right_r = orbit // 2 to create a 1-step staggered elliptical offset on odd spans.

3. Full-Revolution Cyclic Sweep:
   - For each orbit level, rotate the focal points n times around the circular array.
   - Compute the cyclic target indices left = (lm + n - left_r) % n and right = (rm + right_r) % n.
   - Perform directional inversion checks across the circular boundary:
     - If left < right and arr[left] > arr[right], swap them.
     - If left > right and arr[left] < arr[right], swap them.
   - Advance both foci by one step per iteration via rm = (rm + 1) % n and lm = rm - gap.

## Bench
```
=== Sorting Benchmark  (eos_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.016 |           60 |          16 |     0.1 |          - |          -
   100 |      1.022 |        5,100 |         888 |     0.0 |  O(N^1.93) |  O(N^1.74)
  1000 |    108.616 |      501,000 |      84,084 |     0.0 |  O(N^1.99) |  O(N^1.98)
 10000 |  13452.669 |   50,010,000 |   8,126,472 |     0.0 |  O(N^2.00) |  O(N^1.99)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.993 |        5,100 |           0 |     0.0
Reversed       |      0.999 |        5,100 |         380 |     0.0
NearlySorted   |      0.999 |        5,100 |         134 |     0.0
ManyDups       |      1.035 |        5,100 |         240 |     0.0
Sawtooth       |      0.993 |        5,100 |         310 |     0.0
```
