import math
import random
import time


def generate_test_case(n: int, has_solution: bool = True) -> tuple[list[int], int]:
    """Generates an unbiased Subset Sum test case with mixed parity."""
    max_val = 2 ** n
    nums = [random.randint(1, max_val) for _ in range(n)]

    if has_solution:
        secret_subset = random.sample(nums, k=max(1, n // 2))
        target = sum(secret_subset)
    else:
        # Generate a guaranteed unachievable target without artificial even-number bias
        while True:
            target = random.randint(min(nums), sum(nums))
            possible_sums = {0}
            for x in nums:
                possible_sums |= {s + x for s in possible_sums}
            if target not in possible_sums:
                break

    return nums, target

def subset_sum_solver(
    nums: list[int],
    target: int,
    stats: dict | None = None,
    depth: int = 1,
    req_k_min: int = 1,
    req_k_max: int | None = None,
) -> bool:
    """Branch-and-Bound Subset Sum Solver with Multi-Stage Kernelization."""
    if stats is not None:
        stats["calls"] += 1
        if depth > stats["max_depth"]:
            stats["max_depth"] = depth

    def preprocess(
        arr: list[int],
        rem: int,
        cur_k_min: int,
        cur_k_max: int | None,
    ) -> tuple[str, list[int], int, int, int]:
        arr = sorted(x for x in arr if x > 0)
        if rem == 0:
            return ("TRUE", [], 0, 0, 0) if cur_k_min <= 0 else ("FALSE", [], rem, 0, 0)
        if rem < 0 or (cur_k_max is not None and cur_k_max <= 0):
            return "FALSE", [], rem, 0, 0

        k_min = max(1, cur_k_min)
        k_max = cur_k_max if cur_k_max is not None else len(arr)

        changed = True
        while changed:
            changed = False

            # 1. Eliminate elements strictly greater than the remaining target
            filtered = [x for x in arr if x <= rem]
            if len(filtered) != len(arr):
                arr = filtered
                changed = True

            if not arr or len(arr) < k_min:
                return "FALSE", [], rem, 0, 0

            k_max = min(k_max, len(arr))
            if k_min > k_max:
                return "FALSE", [], rem, 0, 0

            total = sum(arr)
            if total < rem:
                return "FALSE", [], rem, 0, 0
            if total == rem:
                return ("TRUE", [], 0, 0, 0) if (k_min <= len(arr) <= k_max) else ("FALSE", [], rem, 0, 0)
            if rem in arr and k_min <= 1 <= k_max:
                return "TRUE", [], 0, 0, 0

            # 2. Number-theoretic pruning (GCD divisibility & parity check)
            g = math.gcd(*arr)
            if g > 1 and rem % g != 0:
                return "FALSE", [], rem, 0, 0

            odd_count = sum(1 for x in arr if x % 2 == 1)
            if rem % 2 == 1 and odd_count == 0:
                return "FALSE", [], rem, 0, 0

            # 3. Fix mandatory elements (elements that cannot be omitted)
            forced = []
            keep = []
            for x in arr:
                if total - x < rem:
                    forced.append(x)
                else:
                    keep.append(x)

            if forced:
                f_len = len(forced)
                rem -= sum(forced)
                arr = keep
                k_min = max(0, k_min - f_len)
                k_max -= f_len
                changed = True
                if rem == 0:
                    return ("TRUE", [], 0, 0, 0) if (k_min <= 0 <= k_max) else ("FALSE", [], rem, 0, 0)
                if rem < 0 or k_max <= 0 or len(arr) < k_min:
                    return "FALSE", [], rem, 0, 0
                continue

            # 4. Prefix-sum cardinality bounding [k_min, k_max]
            length = len(arr)
            prefix = [0] * (length + 1)
            for i, x in enumerate(arr):
                prefix[i + 1] = prefix[i] + x

            local_k_min = 0
            acc = 0
            for i in range(length - 1, -1, -1):
                acc += arr[i]
                local_k_min += 1
                if acc >= rem:
                    break

            local_k_max = 0
            for k in range(1, length + 1):
                if prefix[k] <= rem:
                    local_k_max = k
                else:
                    break

            k_min = max(k_min, local_k_min, 1)
            k_max = min(k_max, local_k_max)

            # Tighten cardinality bounds if all remaining elements are odd
            if odd_count == length:
                target_parity = rem % 2
                if k_min % 2 != target_parity:
                    k_min += 1
                if k_max % 2 != target_parity:
                    k_max -= 1

            if k_min > k_max or k_max == 0 or length < k_min:
                return "FALSE", [], rem, 0, 0

            # 5. Midpoint lower-half sum deficit check
            mid_idx = length // 2
            if mid_idx > 0 and prefix[mid_idx] < rem:
                min_upper = arr[mid_idx]
                need_min = k_min - 1
                min_rest = prefix[need_min] if need_min <= mid_idx else (prefix[need_min + 1] - min_upper)
                if min_upper + min_rest > rem:
                    return "FALSE", [], rem, 0, 0

            # 6. Quartile domain pruning
            if length >= 4:
                q1_idx = length // 4
                q3_idx = (3 * length) // 4
                q1 = arr[q1_idx]
                q3 = arr[q3_idx]

                need_min = k_min - 1
                if need_min <= q3_idx:
                    min_rest = prefix[need_min]
                else:
                    min_rest = prefix[need_min + 1] - q3

                if q3 + min_rest > rem:
                    arr = arr[:q3_idx]
                    changed = True
                    continue

                need_max = k_max - 1
                max_start_idx = length - need_max
                if max_start_idx > q1_idx:
                    max_rest = prefix[length] - prefix[max_start_idx]
                else:
                    max_rest = (prefix[length] - prefix[max_start_idx - 1]) - q1

                if q1 + max_rest < rem:
                    arr = arr[q1_idx + 1:]
                    changed = True
                    continue

        return "CONTINUE", arr, rem, k_min, k_max

    status, arr, rem, k_min, k_max = preprocess(nums, target, req_k_min, req_k_max)
    if status == "TRUE":
        return True
    if status == "FALSE" or not arr:
        return False

    hi = arr[-1]
    rest = arr[:-1]
    rest_len = len(rest)

    inc_k_min = max(1, k_min - 1)
    inc_k_max = k_max - 1

    # Standard branching: include hi first, then exclude hi
    if rem >= hi and inc_k_max >= 1 and rest_len >= inc_k_min:
        if subset_sum_solver(rest, rem - hi, stats, depth + 1, inc_k_min, inc_k_max):
            return True

    if rest_len >= k_min:
        if subset_sum_solver(rest, rem, stats, depth + 1, k_min, k_max):
            return True

    return False



if __name__ == "__main__":
    for n in [10, 12]:
        trials = 1000
        correct_count = 0
        total_calls = 0
        peak_depth = 0
        pure_solve_time = 0.0

        for i in range(trials):
            expected = random.choice([True, False])
            nums, target = generate_test_case(n, has_solution=expected)

            stats = {"calls": 0, "max_depth": 0}
            t0 = time.perf_counter()
            result = subset_sum_solver(nums, target, stats=stats)
            pure_solve_time += time.perf_counter() - t0

            total_calls += stats["calls"]
            peak_depth = max(peak_depth, stats["max_depth"])

            if result == expected:
                correct_count += 1
            else:
                print(f"[ERROR] Mismatch at n={n}, trial {i + 1}/{trials}")
                print(f"Expected: {expected}, Got: {result}, Target: {target}, Nums: {nums}")
                break

        accuracy = (correct_count / trials) * 100
        avg_calls = total_calls / max(1, correct_count)
        print(
            f"n = {n:2d} | Accuracy: {correct_count}/{trials} ({accuracy:.1f}%) | "
            f"Avg Calls: {avg_calls:7.1f} (Max Depth: {peak_depth:2d}) | "
            f"Pure Solve Time: {pure_solve_time:.4f}s"
        )
