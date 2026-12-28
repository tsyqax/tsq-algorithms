# Dup Skip HP (Hoare Partition)
Skip duplication in hoare partition!!  
Below description by AI, because my energy is almost zero.

## Complexity
- Time Complexity (Comparisons): O(N) per partition pass
- Write Complexity (Assignments): O(N) (at most N/2 swaps per pass)
- Space Complexity: O(1) (In-place)
- Stability: false

## Step
1. Pointer Initialization: Set two inward-moving pointers i = low - 1 and j = high + 1.
2. Standard Hoare Scan & Swap: Advance i rightward while arr[i] < pivot and j leftward while arr[j] > pivot; swap elements at i and j until the pointers meet or cross (i >= j).
3. Duplicate Boundary Skipping: At the split boundary, shift j leftward while arr[j] == pivot and i rightward while arr[i] == pivot to exclude equal-to-pivot elements from subsequent partitions.
4. Boundary Return: Return (j, i) representing the end of the left subarray [low, j] and the start of the right subarray [i, high].
