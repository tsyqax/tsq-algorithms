# PossibleCountK

Note: Logic by me, code by AI. Hard to explain, but hey, it works.  
Below description by AI, because my energy is almost zero.

A Branch-and-Bound DFS solver for the Subset Sum problem that iteratively compresses the candidate array before each recursive split using multi-stage preprocessing.

1. Domain Filtering & Boundary Checks
- Sort positive elements in ascending order and remove any element strictly greater than the remaining target (rem).
- Terminate immediately if the remaining array is empty, cannot satisfy the minimum required element count (k_min), or if the total sum is less than rem.
- Return True immediately if the total sum equals rem (within valid count bounds) or if rem exists directly in the array when a single element is allowed.

2. Number-Theoretic Pruning
- Compute the greatest common divisor (GCD) of all remaining elements; terminate with False if GCD > 1 and rem is not divisible by the GCD.
- Terminate with False if rem is odd while no odd elements remain in the array.

3. Mandatory Element Fixation
- Identify elements whose exclusion leaves a remaining sum strictly less than rem (total - x < rem).
- Permanently include these forced elements, subtract their sum from rem, decrement [k_min, k_max], and repeat the preprocessing loop.

4. Prefix-Sum Cardinality Bounding [k_min, k_max]
- Calculate the minimum number of largest elements needed to reach or exceed rem to update k_min.
- Calculate the maximum number of smallest elements that stay within rem to update k_max.
- If all remaining elements are odd, adjust k_min and k_max to match the parity of rem.

5. Midpoint Lower-Half Deficit Check
- If the sum of the lower half of the array is strictly less than rem, verify whether picking at least one element from the upper half plus the smallest remaining elements exceeds rem; if so, terminate with False.

6. Quartile Domain Pruning
- Using the 25th percentile (q1) and 75th percentile (q3) elements as anchors:
  - Upper Elimination: If q3 plus the (k_min - 1) smallest elements exceeds rem, discard the upper 25% slice (arr[:q3_idx]) and re-run preprocessing.
  - Lower Elimination: If q1 plus the (k_max - 1) largest elements falls short of rem, discard the lower 25% slice (arr[q1_idx + 1:]) and re-run preprocessing.

7. Recursive Branching
- Once no further reduction occurs in preprocessing, pick the largest remaining element (hi) and recursively branch into two cases: including hi (rem - hi) and excluding hi (rem), propagating the updated [k_min, k_max] bounds.

# Bench
```text
n = 10 | Accuracy: 3000/3000 (100.0%) | Avg Calls:    20.3 (Max Depth:  8) | Pure Solve Time: 1.1394s
n = 12 | Accuracy: 1000/1000 (100.0%) | Avg Calls:    58.6 (Max Depth: 10) | Pure Solve Time: 1.1438s
n = 14 | Accuracy: 300/300 (100.0%) | Avg Calls:   193.6 (Max Depth: 12) | Pure Solve Time: 1.0373s
n = 16 | Accuracy: 100/100 (100.0%) | Avg Calls:   472.2 (Max Depth: 14) | Pure Solve Time: 1.2626s
```
