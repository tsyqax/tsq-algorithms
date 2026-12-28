# TempMergeSort
use temp for sorting!  
Below description by AI, because my energy is almost zero.

## Complexity
Stability: True
Time Complexity (Comparisons): O(N log N) (Best: Ω(N log N), Empirical: ≈ 0.92 N log2 N)  
Write Complexity (Assignments): O(N log N) (Best: Ω(1), Empirical: ≈ 0.92* N log2 N)  
-> If include writing dynamic list, then 1.383 is Empirical constant!!  
Space Complexity: O(N / 2) worst-case (Best: Ω(log N) stack space, Adaptive: ≈ 0.25 N average)*  

## Step
1. Recursive Partitioning: Recursively divide the array into two sorted subarrays (left to mid, and mid to right) down to single-element base cases, passing a reusable circular chunk pool (pool) across merge calls.
2. Initial Prefix Skip: Advance the left pointer (L) linearly while arr[L] <= arr[R]. If L reaches mid, the subarrays are already in order and the merge terminates immediately with zero writes and zero allocations.
3. State Initialization: Upon encountering the first inversion (arr[L] > arr[R]), initialize or reuse the unrolled circular chunk ring (RingChunk, fixed chunk capacity CAP = 64) as a FIFO waiting queue. Store the displaced arr[L] at head_chk->data[0], write arr[R] into arr[L], and advance L and R.
4. Left Subarray Resolution: While L < mid, resolve arr[L] sequentially and advance L unconditionally at the end of each iteration:
   - If the queue is empty (count == 0), compare arr[L] and arr[R]. If R < right and arr[R] < arr[L], reset chunk indices if at chunk boundary, push arr[L] to tail_chk, write arr[R] to arr[L], and advance R; otherwise leave arr[L] in place.
   - If the queue is non-empty (count > 0), push the displaced arr[L] to tail_chk unconditionally (allocating and linking a new RingChunk between tail_chk and head_chk with zero element copies if the ring is full), then compare arr[R] against head_chk->data[h_idx]:
     - If R < right and arr[R] < head_chk->data[h_idx], increment count, write arr[R] to arr[L], and advance R.
     - Otherwise, pop head_chk->data[h_idx] into arr[L] and advance h_idx (following head_chk->next at chunk boundaries).
5. Right Subarray Resolution & Logical Gap Tracking: Once L reaches mid, advance a write pointer (curr) from mid to right while count > 0 or curr < R, tracking vacated slots logically without writing null markers:
   - If curr < R (vacated garbage slot), fill arr[curr] with arr[R] if the queue is empty or R < right and arr[R] < head_chk->data[h_idx] (advancing R); otherwise pop head_chk->data[h_idx] into arr[curr] and decrement count.
   - If curr == R (active element slot with non-empty queue), check if arr[curr] >= head_chk->data[h_idx]. If so, push the displaced arr[curr] to tail_chk (linking a new RingChunk if full) and pop head_chk->data[h_idx] into arr[curr]. Advance R unconditionally.
6. Pool Cleanup: After the top-level recursive sort completes, break the circular next pointer of pool and deallocate all linked chunks in a single linear pass.


## Bench
```
=== Sorting Benchmark  (temp_merge_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.155 |          549 |         543 |     0.7 |          - |          -
  1000 |      2.229 |        8,704 |       8,749 |     2.8 |  O(N^1.20) |  O(N^1.21)
 10000 |     29.759 |      120,383 |     120,450 |    21.9 |  O(N^1.14) |  O(N^1.14)
100000 |    387.437 |    1,536,387 |   1,536,646 |   231.0 |  O(N^1.11) |  O(N^1.11)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.594 |        4,932 |           0 |     0.0
Reversed       |      2.023 |        5,044 |       9,976 |     4.6
NearlySorted   |      1.048 |        6,271 |       3,156 |     1.1
ManyDups       |      1.913 |        8,481 |       8,005 |     2.9
Sawtooth       |      1.352 |        6,987 |       4,538 |     2.8
```
```
=== Sorting Benchmark  (temp_merge_sort) ===
OS      : Windows (x64)
CPU     : Cores: 12
Compiler: GCC 16.2.0
Config  : Seed=42, Runs=5
ElemSize: Tracked=4B, Raw=4B

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.003 |          538 |         827 |     0.3 |          - |          -
  1000 |      0.053 |        8,703 |      12,976 |     1.3 |  O(N^1.21) |  O(N^1.20)
 10000 |      1.198 |      120,459 |     179,523 |    10.6 |  O(N^1.14) |  O(N^1.14)
100000 |     15.165 |    1,536,414 |   2,296,438 |   101.3 |  O(N^1.11) |  O(N^1.11)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.010 |        4,932 |           0 |     0.0
Reversed       |      0.036 |        5,044 |      14,908 |     2.1
NearlySorted   |      0.017 |        6,265 |       4,668 |     0.5
ManyDups       |      0.034 |        8,440 |      11,791 |     1.3
Sawtooth       |      0.021 |        6,987 |       6,811 |     1.3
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

```
 Sorting & Cache Locality Benchmark (temp_merge_sort)
Config  : Seed=42, Runs=1, CacheLine=64B (16 elems), L1_Sim=8KB (128 lines)

>>> [1] Random Scaling, Complexity & Cache Miss Rate <<<
     N |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%) | Cmp O(N^k)
------------------------------------------------------------------------------------
    10 |        0.046 |           24 |          26 |      1.16% |          -
   100 |        0.159 |          549 |         543 |      0.40% |  O(N^1.36)
   500 |        1.263 |        3,853 |       3,845 |      0.26% |  O(N^1.21)
  1000 |        2.488 |        8,704 |       8,749 |      0.23% |  O(N^1.18)

>>> [2] Edge Patterns Cache & Ops Check (Fixed N = 500) <<<
Pattern        |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%)
--------------------------------------------------------------------------
Sorted         |        0.318 |        2,216 |           0 |      0.72%
Reversed       |        1.065 |        2,272 |       4,488 |      0.27%
NearlySorted   |        0.402 |        2,223 |          34 |      0.71%
ManyDups       |        1.066 |        3,794 |       3,642 |      0.27%
Sawtooth       |        0.756 |        3,247 |       2,045 |      0.37%
```


## Other Algorithms' Bench
### pypy_timsort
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
Config  : Seed=42, Runs=1, CacheLine=64B (16 elems), L1_Sim=8KB (128 lines)

>>> [1] Random Scaling, Complexity & Cache Miss Rate <<<
     N |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%) | Cmp O(N^k)
------------------------------------------------------------------------------------
    10 |        0.066 |           22 |          31 |      1.15% |          -
   100 |        0.442 |          540 |       1,310 |      0.22% |  O(N^1.39)
   500 |        3.228 |        3,812 |       9,520 |      0.14% |  O(N^1.21)
  1000 |        6.714 |        8,628 |      20,040 |      0.13% |  O(N^1.18)

>>> [2] Edge Patterns Cache & Ops Check (Fixed N = 500) <<<
Pattern        |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%)
--------------------------------------------------------------------------
Sorted         |        0.185 |          499 |           0 |      3.21%
Reversed       |        0.269 |          499 |         500 |      1.60%
NearlySorted   |        0.722 |        1,704 |         324 |      1.23%
ManyDups       |        3.242 |        3,515 |       9,373 |      0.15%
Sawtooth       |        1.460 |        1,995 |       1,479 |      0.61%
```

### std::stable_sort

```
=== Sorting Benchmark  (std_stable_sort) ===
OS      : Windows (x64)
CPU     : Cores: 12
Compiler: GCC 16.2.0
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.002 |          589 |         908 |     0.2 |          - |          -
  1000 |      0.018 |        9,803 |      13,244 |     2.0 |  O(N^1.22) |  O(N^1.16)
 10000 |      0.761 |      127,796 |     152,389 |    19.5 |  O(N^1.12) |  O(N^1.06)
100000 |     10.362 |    1,595,157 |   1,921,383 |   195.3 |  O(N^1.10) |  O(N^1.10)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.008 |        5,964 |      11,213 |     2.0
Reversed       |      0.013 |        4,292 |      14,701 |     2.0
NearlySorted   |      0.011 |        7,280 |      11,730 |     2.0
ManyDups       |      0.016 |        9,590 |      13,042 |     2.0
Sawtooth       |      0.011 |        7,953 |      11,776 |     2.0
```

### basic_merge_sort (standard_merge_sort)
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


```
=== Sorting Benchmark  (basic_merge_sort) ===
OS      : Windows (x64)
CPU     : Cores: 12
Compiler: GCC 16.2.0
Config  : Seed=42, Runs=5

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.002 |          538 |       1,344 |     0.4 |          - |          -
  1000 |      0.030 |        8,703 |      19,952 |     3.9 |  O(N^1.21) |  O(N^1.17)
 10000 |      1.018 |      120,459 |     267,232 |    39.1 |  O(N^1.14) |  O(N^1.13)
100000 |     13.228 |    1,536,414 |   3,337,856 |   390.6 |  O(N^1.11) |  O(N^1.10)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.018 |        4,932 |      19,952 |     3.9
Reversed       |      0.018 |        5,044 |      19,952 |     3.9
NearlySorted   |      0.019 |        6,265 |      19,952 |     3.9
ManyDups       |      0.025 |        8,440 |      19,952 |     3.9
Sawtooth       |      0.020 |        6,987 |      19,952 |     3.9
```

```
 Sorting & Cache Locality Benchmark (standard_merge_sort)
Config  : Seed=42, Runs=1, CacheLine=64B (16 elems), L1_Sim=8KB (128 lines)

>>> [1] Random Scaling, Complexity & Cache Miss Rate <<<
     N |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%) | Cmp O(N^k)
------------------------------------------------------------------------------------
    10 |        0.039 |           24 |          28 |      1.61% |          -
   100 |        0.167 |          549 |         597 |      0.55% |  O(N^1.36)
   500 |        1.371 |        3,853 |       4,163 |      0.37% |  O(N^1.21)
  1000 |        4.026 |        8,704 |       9,360 |      0.33% |  O(N^1.18)

>>> [2] Edge Patterns Cache & Ops Check (Fixed N = 500) <<<
Pattern        |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%)
--------------------------------------------------------------------------
Sorted         |        0.727 |        2,216 |       2,216 |      0.48%
Reversed       |        1.051 |        2,272 |       4,488 |      0.36%
NearlySorted   |        0.790 |        2,223 |       2,233 |      0.48%
ManyDups       |        1.193 |        3,794 |       4,030 |      0.38%
Sawtooth       |        0.987 |        3,247 |       3,371 |      0.41%
```
