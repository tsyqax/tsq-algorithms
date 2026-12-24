def temp_merge_sort(arr):
    def merge(left, mid, right):
        L = left
        R = mid

        while L < mid and arr[L] <= arr[R]:
            L += 1
        if L == mid:
            return

        cap = 8
        buf = [None] * cap
        buf[0] = arr[L]
        arr[L] = arr[R]
        L += 1
        R += 1
        head = 0
        tail = 1
        count = 1

        while L < mid:
            if count == 0:
                if not (R >= right or arr[L] <= arr[R]):
                    buf[tail] = arr[L]
                    tail = (tail + 1) % cap
                    count = 1
                    arr[L] = arr[R]
                    R += 1
            else:
                if R < right and arr[R] < buf[head]:
                    if count == cap:
                        new_cap = cap * 2
                        new_buf = [None] * new_cap
                        for i in range(count):
                            new_buf[i] = buf[(head + i) % cap]
                        buf = new_buf
                        head = 0
                        tail = count
                        cap = new_cap
                    buf[tail] = arr[L]
                    count += 1
                    arr[L] = arr[R]
                    R += 1
                else:
                    val_T = buf[head]
                    head = (head + 1) % cap
                    buf[tail] = arr[L]
                    arr[L] = val_T
                tail = (tail + 1) % cap
            L += 1
            
        curr = mid
        while curr < right:
            if count == 0 and curr == R:
                break

            if curr < R:
                if count == 0:
                    arr[curr] = arr[R]
                    R += 1
                elif R >= right or buf[head] <= arr[R]:
                    arr[curr] = buf[head]
                    head = (head + 1) % cap
                    count -= 1
                else:
                    arr[curr] = arr[R]
                    R += 1
            else:
                if arr[curr] >= buf[head]:
                    val_T = buf[head]
                    head = (head + 1) % cap
                    buf[tail] = arr[curr]
                    tail = (tail + 1) % cap
                    arr[curr] = val_T
                R += 1
            curr += 1

    def sort(left, right):
        if right - left <= 1:
            return
        mid = (left + right) // 2
        sort(left, mid)
        sort(mid, right)
        merge(left, mid, right)

    sort(0, len(arr))
