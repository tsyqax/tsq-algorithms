def piws_sort(arr: list) -> None:
	n = len(arr)
	if n <= 1:
		return

	high = n - 1
	v1, v2, v3 = arr[0], arr[n >> 1], arr[high]
	if (v1 < v2) == (v2 < v3):
		pivot_val = v2
	elif (v1 < v3) == (v3 < v2):
		pivot_val = v3
	else:
		pivot_val = v1

	i, j = -1, n
	while True:
		i += 1
		while arr[i] <= pivot_val and i < high:
			i += 1
		j -= 1
		while arr[j] > pivot_val:
			j -= 1
		if i >= j:
			break
		arr[i], arr[j] = arr[j], arr[i]

	for left in range(j - 1, -1, -1):
		key = arr[left]
		k = left
		while k < j and arr[k + 1] < key:
			arr[k] = arr[k + 1]
			k += 1
		if k != left:
			arr[k] = key

	for right in range(j + 2, n):
		key = arr[right]
		k = right
		while k > j + 1 and arr[k - 1] > key:
			arr[k] = arr[k - 1]
			k -= 1
		if k != right:
			arr[k] = key

