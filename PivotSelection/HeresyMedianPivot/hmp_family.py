import os

def hmp_plus(arr, low, high, depth, seed=None):
	n = high - low + 1
	if n <= 5: return
	
	if seed is None: 
		seed = int.from_bytes(os.urandom(8), "little")
	
	mid = low + (n // 2)
	left_size = mid - low
	right_size = high - mid + 1
	q1 = low + (n // 4)
	q3 = high - (n // 4)
	
	s_folded = seed % ((n^depth) | 1)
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
		return v1 if v1 < v4 else v4
	return v3 if v3 < v2 else v2


def hmp3(arr, low, high, depth, total_comp, total_swap):
	n = high - low + 1
	if n <= 3: return
	
	mid = low + (n // 2)
	left_size = mid - low
	right_size = high - mid + 1
	q1 = low + (n // 4)
	q3 = high - (n // 4)
	
	a1 = mid
	a2 = low + (q1 + total_comp + 1) % left_size
	a3 = mid + (q3 + total_swap + depth) % right_size
	
	v1, v2, v3 = arr[a1], arr[a2], arr[a3]
	if (v1 < v2) == (v2 < v3):
		return v2
	if (v1 < v3) == (v3 < v2):
		return v3
	return v1


def hmp5(arr, low, high, depth):
	n = high - low + 1
	if n <= 5: return
	
	mid = low + (n // 2)
	left_size = mid - low
	right_size = high - mid + 1
	q1 = low + (n // 4)
	q3 = high - (n // 4)
	
	a1 = low
	a2 = mid
	a3 = low + (high + n - depth) % n
	a4 = low + (q1 + depth + 1) % left_size
	a5 = mid + (q3 + depth + low) % right_size
	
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
		return v1 if v1 < v4 else v4
	return v3 if v3 < v2 else v2


def hmp7(arr, low, high, depth, total_comp, total_swap):
	n = high - low + 1
	if n <= 7: return
	
	mid = low + (n // 2)
	left_size = mid - low
	right_size = high - mid + 1
	q1 = low + (n // 4)
	q3 = high - (n // 4)
	
	a1 = low
	a2 = mid
	a3 = high
	a4 = low + (q1 + total_comp) % left_size
	a5 = mid + (q3 + total_swap) % right_size
	a6 = low + (mid + n - depth) % n
	a7 = low + (mid + right_size + 2) % n

	v1, v2, v3, v4, v5, v6, v7 = (arr[a1], arr[a2], arr[a3], arr[a4], arr[a5], arr[a6], arr[a7])

	if v1 > v2: v1, v2 = v2, v1
	if v3 > v4: v3, v4 = v4, v3
	if v5 > v6: v5, v6 = v6, v5

	if v1 > v3:
		v1, v3 = v3, v1
		v2, v4 = v4, v2
	if v1 > v5:
		v1, v5 = v5, v1
		v2, v6 = v6, v2

	v1 = v7
	if v1 > v2: v1, v2 = v2, v1

	if v1 > v3:
		v1, v3 = v3, v1
		v2, v4 = v4, v2
	if v1 > v5:
		v1, v5 = v5, v1
		v2, v6 = v6, v2

	if v3 > v5:
		v3, v5 = v5, v3
		v4, v6 = v6, v4

	if v2 < v3:
		return v3
	return v2 if v2 < v5 else v5


def hmp15(arr, low, high, depth, total_comp, total_swap):
	n = high - low + 1
	if n <= 15: return
	
	mid = low + (n // 2)
	left_size = mid - low
	right_size = high - mid + 1
	q1 = low + (n // 4)
	q3 = high - (n // 4)
	
	step = n // 4
	v1, v2, v3, v4, v5 = (arr[low], arr[low + step], arr[low + n // 2], arr[high - step], arr[high])

	if v1 > v2: v1, v2 = v2, v1
	if v3 > v4: v3, v4 = v4, v3

	if v1 > v3:
		v1, v3 = v3, v1
		v2, v4 = v4, v2

	v1 = v5
	if v1 > v2: v1, v2 = v2, v1

	if v1 > v3:
		pivot_val1 = v1 if v1 < v4 else v4
	else:
		pivot_val1 = v3 if v3 < v2 else v2
	
	a1 = low
	a2 = mid
	a3 = low + (high + n - depth) % n
	a4 = low + (q1 + depth + 1) % left_size
	a5 = mid + (q3 + depth + low) % right_size
	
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
		pivot_val2 = v1 if v1 < v4 else v4
	else:
		pivot_val2 = v3 if v3 < v2 else v2

	a1 = mid
	a2 = high
	a3 = low + (mid + total_comp + 1) % left_size
	a4 = low + (low + depth) % n
	a5 = mid + (mid + total_swap) % right_size
	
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
		pivot_val3 = v1 if v1 < v4 else v4
	else:
		pivot_val3 = v3 if v3 < v2 else v2
	
	if (pivot_val1 < pivot_val2) == (pivot_val2 < pivot_val3):
		return pivot_val2
	if (pivot_val1 < pivot_val3) == (pivot_val3 < pivot_val2):
		return pivot_val3
	return pivot_val1
