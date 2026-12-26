def eos_sort(arr: list) -> None:
	n = len(arr)
	if n <= 1: return

	gap = 1 if n % 2 == 0 else 0
	rm = n // 2
	lm = rm - gap

	for orbit in range(n // 2, -gap, -1):
		left_r = (orbit + 1) // 2
		right_r = orbit // 2

		for _ in range(n):
			left = (lm + n - left_r) % n
			right = (rm + right_r) % n

			if (left < right and arr[left] > arr[right]) or (left > right and arr[left] < arr[right]):
				arr[left], arr[right] = arr[right], arr[left]

			rm = (rm + 1) % n
			lm = rm - gap
