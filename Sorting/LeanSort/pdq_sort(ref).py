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


def _partial_insertion_sort(arr: list, low: int, high: int) -> bool:
	if low >= high:
		return True
	limit = 0
	for i in range(low + 1, high + 1):
		if limit > 8:
			return False
		key = arr[i]
		j = i - 1
		if j >= low and arr[j] > key:
			while j >= low and arr[j] > key:
				arr[j + 1] = arr[j]
				j -= 1
			arr[j + 1] = key
			limit += i - (j + 1)
	return True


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


def _sort2(arr: list, a: int, b: int) -> None:
	if arr[b] < arr[a]:
		arr[a], arr[b] = arr[b], arr[a]


def _sort3(arr: list, a: int, b: int, c: int) -> None:
	_sort2(arr, a, b)
	_sort2(arr, b, c)
	_sort2(arr, a, b)


def _partition_right(arr: list, low: int, high: int) -> tuple[int, bool]:
	pivot = arr[low]
	first = low
	last = high + 1

	while True:
		first += 1
		while first <= high and arr[first] < pivot:
			first += 1
		last -= 1
		while last > low and not (arr[last] < pivot):
			last -= 1
		if first >= last:
			break
		arr[first], arr[last] = arr[last], arr[first]

	already_partitioned = first >= last and (first == low + 1 or last == low)
	# 스왑이 한 번도 없었는지 확인
	if first - 1 == last and arr[last] == pivot:
		already_partitioned = True

	pivot_pos = last
	arr[low] = arr[pivot_pos]
	arr[pivot_pos] = pivot
	return pivot_pos, already_partitioned


def _partition_left(arr: list, low: int, high: int) -> int:
	pivot = arr[low]
	first = low
	last = high + 1

	while True:
		last -= 1
		while last > low and pivot < arr[last]:
			last -= 1
		first += 1
		while first <= high and not (pivot < arr[first]):
			first += 1
		if first >= last:
			break
		arr[first], arr[last] = arr[last], arr[first]

	pivot_pos = last
	arr[low] = arr[pivot_pos]
	arr[pivot_pos] = pivot
	return pivot_pos


def _pdqsort_loop(
	arr: list, low: int, high: int, bad_allowed: int, leftmost: bool = True
) -> None:
	while True:
		size = high - low + 1
		if size <= 16:
			_insertion_sort(arr, low, high)
			return

		mid = low + (size >> 1)
		if size > 128:
			# Tukey's Ninther (9-점 샘플링)
			_sort3(arr, low, mid, high)
			_sort3(arr, low + 1, mid - 1, high - 1)
			_sort3(arr, low + 2, mid + 1, high - 2)
			_sort3(arr, mid - 1, mid, mid + 1)
			arr[low], arr[mid] = arr[mid], arr[low]
		else:
			# Median-of-3
			_sort3(arr, mid, low, high)

		# 바로 왼쪽 구역의 피벗과 현재 피벗이 같으면 중복 다수 구간 -> partition_left
		if not leftmost and not (arr[low - 1] < arr[low]):
			low = _partition_left(arr, low, high) + 1
			continue

		pivot_pos, already_partitioned = _partition_right(arr, low, high)
		l_size = pivot_pos - low
		r_size = high - pivot_pos
		highly_unbalanced = l_size < (size >> 3) or r_size < (size >> 3)

		if highly_unbalanced:
			bad_allowed -= 1
			if bad_allowed == 0:
				_heapsort(arr, low, high)
				return

			# 패턴 파괴(Pattern-Defeating) 셔플링
			if l_size >= 16:
				arr[low], arr[low + (l_size >> 2)] = (
					arr[low + (l_size >> 2)],
					arr[low],
				)
				arr[pivot_pos - 1], arr[pivot_pos - (l_size >> 2)] = (
					arr[pivot_pos - (l_size >> 2)],
					arr[pivot_pos - 1],
				)
				if l_size > 128:
					arr[low + 1], arr[low + (l_size >> 2) + 1] = (
						arr[low + (l_size >> 2) + 1],
						arr[low + 1],
					)
					arr[low + 2], arr[low + (l_size >> 2) + 2] = (
						arr[low + (l_size >> 2) + 2],
						arr[low + 2],
					)
					arr[pivot_pos - 2], arr[pivot_pos - (l_size >> 2) - 1] = (
						arr[pivot_pos - (l_size >> 2) - 1],
						arr[pivot_pos - 2],
					)
					arr[pivot_pos - 3], arr[pivot_pos - (l_size >> 2) - 2] = (
						arr[pivot_pos - (l_size >> 2) - 2],
						arr[pivot_pos - 3],
					)

			if r_size >= 16:
				arr[pivot_pos + 1], arr[pivot_pos + 1 + (r_size >> 2)] = (
					arr[pivot_pos + 1 + (r_size >> 2)],
					arr[pivot_pos + 1],
				)
				arr[high], arr[high - (r_size >> 2)] = (
					arr[high - (r_size >> 2)],
					arr[high],
				)
				if r_size > 128:
					arr[pivot_pos + 2], arr[pivot_pos + 2 + (r_size >> 2)] = (
						arr[pivot_pos + 2 + (r_size >> 2)],
						arr[pivot_pos + 2],
					)
					arr[pivot_pos + 3], arr[pivot_pos + 3 + (r_size >> 2)] = (
						arr[pivot_pos + 3 + (r_size >> 2)],
						arr[pivot_pos + 3],
					)
					arr[high - 1], arr[high - (r_size >> 2) - 1] = (
						arr[high - (r_size >> 2) - 1],
						arr[high - 1],
					)
					arr[high - 2], arr[high - (r_size >> 2) - 2] = (
						arr[high - (r_size >> 2) - 2],
						arr[high - 2],
					)
		else:
			if already_partitioned:
				if _partial_insertion_sort(arr, low, pivot_pos - 1) and _partial_insertion_sort(
					arr, pivot_pos + 1, high
				):
					return

		_pdqsort_loop(arr, low, pivot_pos - 1, bad_allowed, leftmost)
		low = pivot_pos + 1
		leftmost = False


def pdq_sort(arr: list) -> None:
	n = len(arr)
	if n <= 1:
		return
	bad_allowed = int(math.log2(n)) + 1
	_pdqsort_loop(arr, 0, n - 1, bad_allowed, True)
