CAP = 64

class RingChunk:
    __slots__ = ('data', 'next')
    def __init__(self, next_chk=None):
        self.data = [None] * CAP
        self.next = next_chk if next_chk is not None else self

def merge(arr, left, mid, right, pool):
    L, R = left, mid
    while L < mid and arr[L] <= arr[R]:
        L += 1
        if L == mid:
            return

    if pool[0] is None:
        pool[0] = RingChunk()
    head_chk = tail_chk = pool[0]

    head_chk.data[0] = arr[L]
    arr[L] = arr[R]
    L += 1
    R += 1
    h_idx, t_idx, count = 0, 1, 1

    while L < mid:
        if count == 0:
            if R < right and arr[R] < arr[L]:
                if t_idx == CAP:
                    tail_chk = head_chk = tail_chk.next
                    t_idx = h_idx = 0
                tail_chk.data[t_idx] = arr[L]
                t_idx += 1
                arr[L] = arr[R]
                R += 1
                count = 1
        else:
            if t_idx == CAP:
                if tail_chk.next is head_chk:
                    tail_chk.next = RingChunk(head_chk)
                tail_chk = tail_chk.next
                t_idx = 0
            tail_chk.data[t_idx] = arr[L]
            t_idx += 1

            if R < right and arr[R] < head_chk.data[h_idx]:
                arr[L] = arr[R]
                R += 1
                count += 1
            else:
                arr[L] = head_chk.data[h_idx]
                h_idx += 1
                if h_idx == CAP:
                    h_idx = 0
                    head_chk = head_chk.next
        L += 1

    curr = mid
    while curr < right and (count > 0 or curr < R):
        if curr < R:
            if count == 0 or (R < right and arr[R] < head_chk.data[h_idx]):
                arr[curr] = arr[R]
                R += 1
            else:
                arr[curr] = head_chk.data[h_idx]
                h_idx += 1
                if h_idx == CAP:
                    h_idx = 0
                    head_chk = head_chk.next
                count -= 1
        else:
            if arr[curr] >= head_chk.data[h_idx]:
                if t_idx == CAP:
                    if tail_chk.next is head_chk:
                        tail_chk.next = RingChunk(head_chk)
                    tail_chk = tail_chk.next
                    t_idx = 0
                tail_chk.data[t_idx] = arr[curr]
                t_idx += 1
                arr[curr] = head_chk.data[h_idx]
                h_idx += 1
                if h_idx == CAP:
                    h_idx = 0
                    head_chk = head_chk.next
            R += 1
        curr += 1

def sort2(arr, left, right, pool):
    if right - left <= 1:
        return
    mid = (left + right) // 2
    sort2(arr, left, mid, pool)
    sort2(arr, mid, right, pool)
    merge(arr, left, mid, right, pool)

def temp_merge_sort(arr):
    pool = [None]
    sort2(arr, 0, len(arr), pool)
