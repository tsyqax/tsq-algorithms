# TempMergeSort
use temp for sorting!  
Below description by AI, because my energy is almost zero.

## Complexity
Time Complexity (Comparisons): O(N log N) (Best: Ω(N log N), Empirical: ≈ 0.92 N log2 N)  
Write Complexity (Assignments): O(N log N) (Best: Ω(1), Empirical: ≈ 0.88 N log2 N)  
Space Complexity: O(N / 2) worst-case (Best: Ω(log N) stack space, Adaptive: ≈ 0.25 N average)*  
*Worst Space Complexity could be jump to N, but this due to allocate dynamic list!!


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
