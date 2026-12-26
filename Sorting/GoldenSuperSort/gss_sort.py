def gss_sort(arr: list) -> None:
	n = len(arr)
	if n == 0: return
	
	mid = n // 2
	if arr[mid] < arr[0]:
		arr[mid], arr[0] = arr[0], arr[mid]
	
	m = 0
	w_left = 0
	counter = 0

	while True:
		swapped = False
		m += 1
		step = round((m+1) * 1.6181)
		w_mid = step % n
		w_left = (w_left + 1) % n 
		
		if w_left == w_mid: continue
		
		if w_mid > w_left and arr[w_left] > arr[w_mid]:
			arr[w_left], arr[w_mid] = arr[w_mid], arr[w_left]
			swapped = True
			counter = 0
		if w_mid < w_left and arr[w_mid] > arr[w_left]:
			arr[w_left], arr[w_mid] = arr[w_mid], arr[w_left]
			swapped = True
			counter = 0
		
		if swapped == False:
			counter += 1
		
		if counter > n * n:
			break
	
