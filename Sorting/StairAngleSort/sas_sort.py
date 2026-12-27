def sas_sort(arr: list) -> None:
    n = len(arr)
    if n <= 1:
        return

    for start in range(n - 1):
        curr_len = n - start

        while curr_len > 1:
            bot_len = curr_len // 2
            top_len = curr_len - bot_len
			
            for i in range(bot_len):
                top = start + i
                bottom = start + top_len + i
                if arr[top] > arr[bottom]:
                    arr[top], arr[bottom] = arr[bottom], arr[top]

            curr_len = top_len
