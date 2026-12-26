def gcs_sort(arr: list) -> None:
	n = len(arr)
	if n <= 1: return
	
	i = 0
	no = 0
	swapped = False
	step = 0
	ranger = int(n * 0.618)
	
	while not (step == 1 and not swapped):
		swapped = False
		m = (n - no * no * 1.618) * 2
		step = max(1, int(m * 1.6181))
		limit = n if step == 1 else ranger

		for k in range(limit):
			j = (i + step) % n
			if (i > j and arr[i] < arr[j]) or (i < j and arr[i] > arr[j]):
				arr[i], arr[j] = arr[j], arr[i]
				swapped = True
			i = (i + 1) % n
		no += 1
