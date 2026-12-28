import math


def _insertion_sort(arr: list, low: int, high: int) -> None:
    for i in range(low + 1, high + 1):
        key = arr[i]
        j = i - 1
        while j >= low and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        if j + 1 != i:
            arr[j + 1] = key


def _sift_down(arr: list, start: int, end: int, offset: int) -> None:
    root = start
    while True:
        child = (root << 1) + 1
        if child > end:
            break
        if child + 1 <= end and arr[offset + child] < arr[offset + child + 1]:
            child += 1
        if arr[offset + root] < arr[offset + child]:
            arr[offset + root], arr[offset + child] = (
                arr[offset + child],
                arr[offset + root],
            )
            root = child
        else:
            break


def _heapsort(arr: list, low: int, high: int) -> None:
    n = high - low + 1
    for start in range((n - 2) // 2, -1, -1):
        _sift_down(arr, start, n - 1, low)
    for end in range(n - 1, 0, -1):
        arr[low], arr[low + end] = arr[low + end], arr[low]
        _sift_down(arr, 0, end - 1, low)


def _median_of_3(arr: list, low: int, mid: int, high: int):
    v1, v2, v3 = arr[low], arr[mid], arr[high]
    if (v1 < v2) == (v2 < v3):
        return v2
    if (v1 < v3) == (v3 < v2):
        return v3
    return v1


def _introsort_loop(arr: list, low: int, high: int, depth_limit: int) -> None:
    while high - low + 1 > 16:
        if depth_limit == 0:
            _heapsort(arr, low, high)
            return

        depth_limit -= 1
        pivot = _median_of_3(arr, low, low + ((high - low) >> 1), high)

        i = low - 1
        j = high + 1
        while True:
            i += 1
            while arr[i] < pivot:
                i += 1
            j -= 1
            while arr[j] > pivot:
                j -= 1
            if i >= j:
                break
            arr[i], arr[j] = arr[j], arr[i]
		
		# tail blabla
        if j - low < high - j:
            _introsort_loop(arr, low, j, depth_limit)
            low = j + 1
        else:
            _introsort_loop(arr, j + 1, high, depth_limit)
            high = j

    if high > low:
        _insertion_sort(arr, low, high)


def intro_sort(arr: list) -> None:
    n = len(arr)
    if n <= 1:
        return
    depth_limit = 2 * int(math.log2(n))
    _introsort_loop(arr, 0, n - 1, depth_limit)
