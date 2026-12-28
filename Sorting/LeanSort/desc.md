# LeanSort
HMP-Plus + Dup Skip HP + PIWS !!  
My favorite...  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N log N) (Best/Sorted/Reversed: Ω(N), Average/Empirical: ≈ 1.14 N log2 N, Adversarial Collapse Probability: 1 / 2^k where k = seed bits)
- Write Complexity (Assignments): O(N log N) (Best/Sorted: Ω(1), Reversed: O(N), Average/Empirical: ≈ 0.59 N log2 N in Python / ≈ 0.83 N log2 N in C++ due to 3-write std::swap)
- Space Complexity: O(log N) (In-place recursive stack)
- Stability: false

## Step
1. Cryptographic Seed Initialization: Generate a 64-bit random seed (ex: os.urandom / std::random_device) once at entry.
2. Small-Subarray Cutoff (PIWS): When subarray size n <= 24, finish sorting immediately using PivotInsertionWaveSort (single Hoare partition followed by inward bidirectional insertion sort).
3. Adversarial Pivot Selection (HMP-Plus): For larger partitions, mix the seed with runtime subarray states (n, depth, q1, q3, low, high) to select 5 stratified indices and resolve their median in 6 comparisons.
4. Duplicate-Skipping Partition (Dup Skip HP): Partition elements with a two-pointer Hoare scan and shrink boundaries j and i inward to skip contiguous elements equal to the pivot.
5. Recursive Divide: Recursively sort the remaining left [low, j] and right [i, high] subarrays with depth + 1.

## Bench
```
=== Sorting Benchmark  (lean_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)
Leansort use seed for security, so memory usage is little big in Python

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.005 |           26 |          13 |     0.1 |          - |          -
   100 |      0.078 |          805 |         421 |     0.6 |  O(N^1.49) |  O(N^1.51)
  1000 |      1.076 |       11,123 |       6,295 |     0.8 |  O(N^1.14) |  O(N^1.17)
 10000 |     14.487 |      151,630 |      78,558 |     5.2 |  O(N^1.13) |  O(N^1.10)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.034 |          454 |           0 |     0.3
Reversed       |      0.044 |          455 |         100 |     0.3
NearlySorted   |      0.036 |          454 |           2 |     0.3
ManyDups       |      0.068 |          691 |         389 |     0.3
Sawtooth       |      0.063 |          608 |         303 |     0.4
```

```
 Sorting & Cache Locality Benchmark (lean_sort)
Config  : Seed=42, Runs=1, CacheLine=64B (16 elems), L1_Sim=8KB (128 lines)

>>> [1] Random Scaling, Complexity & Cache Miss Rate <<<
     N |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%) | Cmp O(N^k)
------------------------------------------------------------------------------------
    10 |        0.039 |           26 |          13 |      1.72% |          -
   100 |        0.125 |          800 |         504 |      0.38% |  O(N^1.49)
   500 |        0.577 |        5,224 |       2,957 |      0.28% |  O(N^1.17)
  1000 |        1.347 |       11,238 |       6,155 |      0.26% |  O(N^1.11)

>>> [2] Edge Patterns Cache & Ops Check (Fixed N = 500) <<<
Pattern        |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%)
--------------------------------------------------------------------------
Sorted         |        0.446 |        3,693 |           0 |      0.76%
Reversed       |        0.404 |        3,694 |         500 |      0.61%
NearlySorted   |        0.410 |        3,695 |          51 |      0.74%
ManyDups       |        0.450 |        3,513 |       1,790 |      0.42%
Sawtooth       |        0.559 |        4,595 |       2,180 |      0.35%
```

```
=== Sorting Benchmark  (lean_sort) ===
OS      : Windows (x64)
CPU     : Cores: 12
Compiler: GCC 16.2.0
Config  : Seed=42, Runs=5
ElemSize: Tracked=4B, Raw=4B

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.001 |          747 |         610 |     0.0 |          - |          -
  1000 |      0.029 |       11,865 |       8,998 |     0.0 |  O(N^1.20) |  O(N^1.17)
 10000 |      0.865 |      152,034 |     113,725 |     0.0 |  O(N^1.11) |  O(N^1.10)
100000 |     11.096 |    1,890,200 |   1,374,024 |     0.0 |  O(N^1.09) |  O(N^1.08)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.009 |        8,574 |         936 |     0.0
Reversed       |      0.009 |        8,574 |       2,436 |     0.0
NearlySorted   |      0.009 |        8,577 |         986 |     0.0
ManyDups       |      0.011 |        7,271 |       5,614 |     0.0
Sawtooth       |      0.013 |       10,633 |       7,766 |     0.0
```

## Other Algoritms' Bench
### pdqsort
```
=== Sorting Benchmark  (pdq_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.005 |           32 |          32 |     0.1 |          - |          -
   100 |      0.066 |          636 |         462 |     0.0 |  O(N^1.30) |  O(N^1.16)
  1000 |      0.977 |       10,356 |       6,404 |     0.0 |  O(N^1.21) |  O(N^1.14)
 10000 |     14.397 |      144,540 |      81,072 |     0.0 |  O(N^1.14) |  O(N^1.10)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.033 |          413 |          28 |     0.0
Reversed       |      0.036 |          413 |         128 |     0.0
NearlySorted   |      0.033 |          413 |          30 |     0.0
ManyDups       |      0.051 |          525 |         204 |     0.0
Sawtooth       |      0.053 |          577 |         188 |     0.0
```

```
 Sorting & Cache Locality Benchmark (pdq_sort)
Config  : Seed=42, Runs=1, CacheLine=64B (16 elems), L1_Sim=8KB (128 lines)

>>> [1] Random Scaling, Complexity & Cache Miss Rate <<<
     N |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%) | Cmp O(N^k)
------------------------------------------------------------------------------------
    10 |        0.033 |           32 |          32 |      1.02% |          -
   100 |        0.096 |          636 |         462 |      0.43% |  O(N^1.30)
   500 |        0.524 |        4,882 |       2,912 |      0.29% |  O(N^1.27)
  1000 |        1.316 |       10,356 |       6,404 |      0.26% |  O(N^1.08)

>>> [2] Edge Patterns Cache & Ops Check (Fixed N = 500) <<<
Pattern        |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%)
--------------------------------------------------------------------------
Sorted         |        0.337 |        3,088 |         124 |      0.81%
Reversed       |        0.314 |        3,088 |         648 |      0.64%
NearlySorted   |        0.305 |        3,152 |         243 |      0.76%
ManyDups       |        0.319 |        2,945 |       1,104 |      0.60%
Sawtooth       |        0.516 |        4,465 |       2,125 |      0.35%
```

### std::sort
```
=== Sorting Benchmark  (std_sort) ===
OS      : Windows (x64)
CPU     : Cores: 12
Compiler: GCC 16.2.0
Config  : Seed=42, Runs=5
ElemSize: Tracked=4B, Raw=4B

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
   100 |      0.001 |          825 |         688 |     0.0 |          - |          -
  1000 |      0.014 |       11,688 |       9,734 |     0.0 |  O(N^1.15) |  O(N^1.15)
 10000 |      0.734 |      168,678 |     118,182 |     0.0 |  O(N^1.16) |  O(N^1.08)
100000 |      9.670 |    1,982,977 |   1,426,570 |     0.0 |  O(N^1.07) |  O(N^1.08)

>>> [2] Edge Patterns (Fixed N = 1000) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.008 |       10,621 |       3,288 |     0.0
Reversed       |      0.006 |        8,138 |       4,620 |     0.0
NearlySorted   |      0.008 |       10,621 |       3,336 |     0.0
ManyDups       |      0.011 |        8,260 |       9,363 |     0.0
Sawtooth       |      0.012 |       12,299 |       8,431 |     0.0
```
