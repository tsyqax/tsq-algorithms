def standard_merge_sort(arr):
    n = len(arr)
    if n <= 1:
        return
    aux = [None] * n

    def merge(left, mid, right):
        for idx in range(left, right):
            aux[idx] = arr[idx]

        i = left
        j = mid
        k = left

        while i < mid and j < right:
            if aux[i] <= aux[j]:
                arr[k] = aux[i]
                i += 1
            else:
                arr[k] = aux[j]
                j += 1
            k += 1

        while i < mid:
            arr[k] = aux[i]
            i += 1
            k += 1

    def sort(left, right):
        if right - left <= 1:
            return
        mid = (left + right) // 2
        sort(left, mid)
        sort(mid, right)
        merge(left, mid, right)

    sort(0, n)
