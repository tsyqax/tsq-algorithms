# TempMergeSort
use temp for sorting!  
Below description by AI, because my energy is almost zero.

## Complexity
Stability: True
Time Complexity (Comparisons): O(N log N) (Best: Ω(N log N), Empirical: ≈ 0.92 N log2 N)  
Write Complexity (Assignments): O(N log N) (Best: Ω(1), Empirical: ≈ 0.88* N log2 N)  
-> If include writing dynamic list, then 0.92 is Empirical constant!!  
Space Complexity: O(N / 2) worst-case (Best: Ω(log N) stack space, Adaptive: ≈ 0.25 N average)*  
-> Worst Space Complexity could be jump to N, but this due to allocate dynamic list!!

## Step
1. Recursive Partitioning: Recursively divide the array into two sorted subarrays (left to mid, and mid to right) down to single-element base cases before initiating the merge phase.
2. Initial Prefix Skip: Advance the left pointer (L) linearly while arr[L] <= arr[R] and the temporary queue is empty. If L reaches mid, the subarrays are already in order and the merge terminates immediately with zero writes.
3. State Initialization: Upon encountering the first inversion (arr[L] > arr[R]), allocate a dynamic circular buffer (buf, initial capacity 16) to act as a FIFO waiting queue. Store the displaced arr[L] at index 0, write arr[R] into arr[L], and advance L and R.
4. Left Subarray Resolution: While L < mid, fill arr[L] sequentially and advance L unconditionally at the end of each iteration:
   - If the buffer is empty (count == 0), compare arr[L] and arr[R]. If arr[R] < arr[L], push arr[L] to the buffer tail, write arr[R] to arr[L], and advance R; otherwise leave arr[L] in place.
   - If the buffer is non-empty (count > 0), compare arr[R] against the buffer front (buf[head]):
     - If R < right and arr[R] < buf[head], expand buf (doubling capacity) if full, store arr[L] at the buffer tail, write arr[R] to arr[L], and advance R.
     - Otherwise, pop buf[head] to write into arr[L] and store the displaced arr[L] at the buffer tail. Advance the buffer tail pointer unconditionally.
5. Right Subarray Resolution & Logical Gap Tracking: Once L reaches mid, advance a write pointer (curr) from mid to right unconditionally on each step, tracking vacated slots logically without writing null markers:
   - If the buffer is empty (count == 0) and curr == R, terminate the merge early as all remaining elements are already in place.
   - If curr < R (vacated garbage slot), fill arr[curr] with arr[R] if the buffer is empty or arr[R] < buf[head] (advancing R); otherwise pop buf[head] into arr[curr].
   - If curr == R (active element slot with non-empty buffer), check if arr[curr] >= buf[head]. If so, pop buf[head] into arr[curr] and push the displaced arr[curr] to the buffer tail. Advance R unconditionally.

## Bench
```
=== Sorting Benchmark  (temp_merge_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.187 |          549 |         543 |     0.8 |          - |          -
  1000 |      2.700 |        8,704 |       8,749 |     3.5 |  O(N^1.20) |  O(N^1.21)
 10000 |     38.056 |      120,383 |     120,450 |    48.5 |  O(N^1.14) |  O(N^1.14)
100000 |    487.235 |    1,536,387 |   1,536,646 |   384.5 |  O(N^1.11) |  O(N^1.11)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.632 |        4,932 |           0 |     0.4
Reversed       |      2.735 |        5,044 |       9,976 |     6.5
NearlySorted   |      1.178 |        6,271 |       3,156 |     0.5
ManyDups       |      2.334 |        8,481 |       8,005 |     3.5
Sawtooth       |      1.610 |        6,987 |       4,538 |     3.5
```
```
--- Stability Benchmark ---
Target : temp_merge_sort
Sizes  : (10, 100, 1000), Seed=43

[N = 10]
  AllEqual        : PASS
  HighDups        : PASS
  MediumDups      : PASS
  ShuffledPairs   : PASS
  ReversedDups    : PASS
  SawtoothDups    : PASS

[N = 100]
  AllEqual        : PASS
  HighDups        : PASS
  MediumDups      : PASS
  ShuffledPairs   : PASS
  ReversedDups    : PASS
  SawtoothDups    : PASS

[N = 1000]
  AllEqual        : PASS
  HighDups        : PASS
  MediumDups      : PASS
  ShuffledPairs   : PASS
  ReversedDups    : PASS
  SawtoothDups    : PASS

Summary: 18 / 18 Passed
```

## Other Algorithms' Bench
```
=== Sorting Benchmark  (pypy_timsort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.377 |          540 |       1,310 |     2.0 |          - |          -
  1000 |      6.543 |        8,628 |      20,040 |     6.8 |  O(N^1.20) |  O(N^1.18)
 10000 |     90.226 |      119,789 |     186,836 |    59.2 |  O(N^1.14) |  O(N^0.97)
100000 |   1199.623 |    1,529,291 |   2,389,865 |   586.4 |  O(N^1.11) |  O(N^1.11)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.330 |          999 |           0 |     0.3
Reversed       |      0.461 |          999 |       1,000 |     0.3
NearlySorted   |      1.703 |        2,806 |       3,147 |     5.4
ManyDups       |      5.369 |        6,772 |      18,272 |     6.2
Sawtooth       |      2.772 |        4,389 |       3,366 |     6.5
```

```
=== Sorting Benchmark  (standard_merge_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.164 |          549 |         597 |     1.4 |          - |          -
  1000 |      2.216 |        8,704 |       9,360 |     8.3 |  O(N^1.20) |  O(N^1.20)
 10000 |     30.839 |      120,383 |     125,936 |    78.6 |  O(N^1.14) |  O(N^1.13)
100000 |    391.292 |    1,536,387 |   1,591,832 |   781.7 |  O(N^1.11) |  O(N^1.10)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      1.455 |        4,932 |       4,932 |     8.3
Reversed       |      1.789 |        5,044 |       9,976 |     8.3
NearlySorted   |      1.598 |        6,271 |       6,314 |     8.3
ManyDups       |      1.972 |        8,481 |       8,952 |     8.3
Sawtooth       |      1.697 |        6,987 |       7,197 |     8.3
```
