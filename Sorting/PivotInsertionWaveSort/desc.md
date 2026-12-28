# Pivot Insertion Wave Sort
Use pivot for insertion sort!!  
Below description by AI, because my energy is almost zero.

PIWS (Partitioned Inward Insertion Sort) is designed as a lightweight, fast terminal sorting routine, making it ideal as a small-subarray cutoff inside hybrid sorting algorithms (such as Quicksort or Introsort).

## Complexity
- Time Complexity (Comparisons): O(N^2) (Best/Sorted/Reversed: Ω(N), Empirical Random: ≈ O(N^1.73 ~ N^2.03))
- Write Complexity (Assignments): O(N^2) (Best/Sorted: Ω(1), Reversed: O(N), Empirical Random: ≈ O(N^1.96 ~ N^2.03))
- Space Complexity: O(1) (In-place)
- Stability: false

## Step
1. Median-of-3 Pivot Selection: Select the median value among the first, middle, and last elements (arr[0], arr[n >> 1], arr[n - 1]).
2. Single Hoare Partition: Perform a single two-pointer Hoare partition pass around the pivot, splitting the array into a left partition (<= pivot) and a right partition (>= pivot) at boundary j.
3. Inward Left Insertion Sort: Iterate backward from j - 1 down to 0, shifting smaller elements right to sort the left half inward toward the boundary.
4. Outward Right Insertion Sort: Iterate forward from j + 2 up to n - 1, shifting larger elements left to sort the right half inward toward the boundary.

## Bench
```
=== Sorting Benchmark  (piws_sort) ===
OS      : Windows-11-10.0.26300-SP0 (AMD64)
CPU     : AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (Cores: 12)
Python  : CPython 3.15.2
Config  : Seed=42, Runs=5
ElemSize: Tracked=40B, Raw=28B
Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)

>>> [1] Random Scaling & Complexity <<<
     N |   Time(ms) |  Comparisons |      Writes | Mem(KB) | Cmp O(N^k) | Wrt O(N^k)
------------------------------------------------------------------------------------
    10 |      0.004 |           26 |          13 |     0.1 |          - |          -
   100 |      0.139 |        1,412 |       1,359 |     0.0 |  O(N^1.73) |  O(N^2.02)
  1000 |     10.788 |      123,387 |     122,853 |     0.0 |  O(N^1.94) |  O(N^1.96)
 10000 |   1669.366 |   13,296,305 |  13,291,049 |     0.0 |  O(N^2.03) |  O(N^2.03)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.016 |          202 |           0 |     0.0
Reversed       |      0.018 |          202 |         100 |     0.0
NearlySorted   |      0.014 |          202 |           2 |     0.0
ManyDups       |      0.136 |        1,449 |       1,362 |     0.0
Sawtooth       |      0.174 |        1,979 |       1,874 |     0.0
```

### Insertion sort Bench
```
=== Sorting Benchmark  (insertion_sort) ===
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
   100 |      0.183 |        2,394 |       2,393 |     0.0 |  O(N^1.87) |  O(N^1.87)
  1000 |     22.814 |      238,487 |     238,485 |     0.0 |  O(N^2.00) |  O(N^2.00)
 10000 |   3513.782 |   25,086,677 |  25,086,678 |     0.0 |  O(N^2.02) |  O(N^2.02)

>>> [2] Edge Patterns (Fixed N = 100) <<<
Pattern        |   Time(ms) |  Comparisons |      Writes | Mem(KB)
------------------------------------------------------------------
Sorted         |      0.011 |           99 |           0 |     0.0
Reversed       |      0.371 |        4,950 |       5,049 |     0.0
NearlySorted   |      0.026 |          232 |         200 |     0.0
ManyDups       |      0.174 |        2,177 |       2,168 |     0.0
Sawtooth       |      0.164 |        2,124 |       2,106 |     0.0
```
