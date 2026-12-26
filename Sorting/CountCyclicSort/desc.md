# CountCyclicSort 
Using ring cycle for sort!  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N^2) (Best: Ω(N), Average/Empirical: ≈ O(N^1.51 ~ N^1.82))
- Write Complexity (Assignments): O(N^2) (Worst/Reversed Empirical: O(N^2), Random Empirical: ≈ O(N^1.47 ~ N^1.71), Best: Ω(1))
- Space Complexity: O(1) (In-place)
- Stability: false

## Step
1. Multi-Pointer & Stagnation Initialization:
   - Initialize the primary pointer (slow = 0) and auxiliary pointers (fast = 0, bef_mid = 0).
   - Set up a monotonic step counter (m = 0) and two stagnation trackers (count = 0, count2 = 0).

2. Cyclic Mid-Pointer Probing (new_mid):
   - On each iteration, increment m and advance new_mid (m % n), adding 1 if it collides with bef_mid.
   - Compare arr[new_mid] against arr[slow] using directional inversion checks:
     - If new_mid < slow and arr[new_mid] > arr[slow], swap them.
     - If new_mid > slow and arr[new_mid] < arr[slow], swap them.
   - If a swap occurs, reset both count and count2 to 0; otherwise increment count2.

3. Stride-1.3 Fast Jump (fast):
   - Whenever count2 > 0, compute fast = (slow + int(m * 1.3)) % n.
   - Perform the same directional inversion check between arr[fast] and arr[slow].
   - Upon a swap, reset count = 0 and set swapped1 = True.

4. Conditional Sequential Advance (slow vs slow1):
   - Only if not swapped1, compute slow1 = (slow + 1) % n and compare arr[slow] with arr[slow1], resetting count = 0 if swapped.
   - At the end of the iteration, assign slow = slow1 (advancing slow when fast did not swap, or holding its previous slow1 position if fast swapped).

5. Full-Cycle Stagnation Termination (count < n):
   - Repeat the loop while count < n.
   - Once N consecutive iterations pass without any swap resetting count, the algorithm terminates.


## Bench
```
=== Sorting Benchmark  (ccs_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.024 |          129 |          28 |     0.1 |          - |          -
   100 |      0.955 |        5,978 |       1,436 |     0.2 |  O(N^1.67) |  O(N^1.71)
  1000 |     33.191 |      195,403 |      51,070 |     0.1 |  O(N^1.51) |  O(N^1.55)
 10000 |   2274.366 |   12,796,036 |   1,504,570 |     0.0 |  O(N^1.82) |  O(N^1.47)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.044 |          299 |           0 |     0.0
Reversed       |      3.897 |       24,699 |       9,900 |     0.0
NearlySorted   |      0.525 |        3,317 |         266 |     0.0
ManyDups       |      0.813 |        5,169 |         870 |     0.0
Sawtooth       |      0.729 |        4,247 |         762 |     0.0
```
