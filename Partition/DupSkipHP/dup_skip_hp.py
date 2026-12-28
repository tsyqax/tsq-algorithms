def dup_skip_hp(arr: list, low: int, high: int, pivot) -> tuple[int, int]:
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

	if not i == j or arr[j] == pivot:
		while j >= low and arr[j] == pivot:
			j -= 1
		while i <= high and arr[i] == pivot:
			i += 1

  return j, i
	#depth = depth + 1
    '''
	if j > low:
        quicksort(low, j, depth)
    if i < high:
        quicksort(i, high, depth)
	'''
