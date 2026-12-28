import os

#print("Leansort use seed for security, so memory usage is little big in Python")
def lean_sort(arr: list) -> None:
	n = len(arr)
	if n > 1:
		_sort(arr, 0, n - 1, 0, int.from_bytes(os.urandom(8), "little"))


def _sort(arr, low, high, depth, seed):
	n = high - low + 1
	if n <= 24:
		v1, v2, v3 = arr[low], arr[low + (n // 2)], arr[high]
		if (v1 < v2) == (v2 < v3):
			pivot_val = v2
		elif (v1 < v3) == (v3 < v2):
			pivot_val = v3
		else:
			pivot_val = v1

		i, j = low - 1, high + 1
		while True:
			i += 1
			while arr[i] <= pivot_val and i < high:
				i += 1
			j -= 1
			while arr[j] > pivot_val and j > low:
				j -= 1
			if i >= j:
				break
			arr[i], arr[j] = arr[j], arr[i]

		for left in range(j - 1, low - 1, -1):
			key = arr[left]
			k = left
			while k < j and arr[k + 1] < key:
				arr[k] = arr[k + 1]
				k += 1
			if k != left:
				arr[k] = key

		for right in range(j + 2, high + 1):
			key = arr[right]
			k = right
			while k > j + 1 and arr[k - 1] > key:
				arr[k] = arr[k - 1]
				k -= 1
			if k != right:
				arr[k] = key
		return

	# Hmp Plus (hmp_family.py)
	mid = low + (n // 2)
	left_size = mid - low
	right_size = high - mid + 1
	q1 = low + (n // 4)
	q3 = high - (n // 4)

	s_folded = seed % ((n ^ depth) | 1)
	t1 = (seed ^ n) + (q1 ^ depth)
	t2 = (s_folded + depth) ^ (q3 + n)
	h = (t1 ^ t2) + (low ^ high)

	a1 = low + ((h ^ (q1 + n)) + (depth ^ q3)) % left_size
	a2 = low + ((h + (depth ^ n)) ^ (q1 + mid)) % left_size
	a3 = mid + ((h ^ (mid + depth)) + (q1 ^ n)) % right_size
	a4 = mid + (h + (q1 ^ depth) ^ (q3 + n) ^ a1) % right_size
	a5 = mid

	v1, v2, v3, v4, v5 = arr[a1], arr[a2], arr[a3], arr[a4], arr[a5]

	if v1 > v2:
		v1, v2 = v2, v1
	if v3 > v4:
		v3, v4 = v4, v3

	if v1 > v3:
		v1, v3 = v3, v1
		v2, v4 = v4, v2

	v1 = v5
	if v1 > v2:
		v1, v2 = v2, v1

	if v1 > v3:
		pivot = v1 if v1 < v4 else v4
	else:
		pivot = v3 if v3 < v2 else v2

	# Dup Skip HP (dup_skip_hp.py)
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

	while j >= low and arr[j] == pivot:
		j -= 1
	while i <= high and arr[i] == pivot:
		i += 1

	depth = depth + 1
	if j > low:
		_sort(arr, low, j, depth, seed)
	if i < high:
		_sort(arr, i, high, depth, seed)
