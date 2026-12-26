def ccs_sort(arr: list) -> None:
	slow = 0
	fast = 0
	count = 0
	count2 = 0
	bef_mid = 0
	m = 0
	n = len(arr)
	if n == 0: return
	
	swapped2 = False
	
	while count < n:
		m += 1
		new_mid = m % n
		swapped1 = False
		count += 1
		if new_mid == bef_mid:
			new_mid += 1
		
		bef_mid = new_mid
		
		if (new_mid < slow and arr[new_mid] > arr[slow]) or (new_mid > slow and arr[new_mid] < arr[slow]):
			arr[new_mid], arr[slow] = arr[slow], arr[new_mid]
			count2 = 0
			count = 0
		else:
			count2 += 1
		
		if count2 > 0:
			fast = (slow + int(m * 1.3)) % n
			if (fast > slow and arr[fast] < arr[slow]) or (fast < slow and arr[fast] > arr[slow]):
				arr[fast], arr[slow] = arr[slow], arr[fast]
				count = 0
				swapped1 = True
		
		if not swapped1:
			slow1 = (slow + 1) % n
			if (slow > slow1 and arr[slow] < arr[slow1]) or (slow < slow1 and arr[slow] > arr[slow1]):
				arr[slow], arr[slow1] = arr[slow1], arr[slow]
				count = 0
		
		slow = slow1
