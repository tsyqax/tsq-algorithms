from typing import Dict, List, Optional, Tuple


def try_three_tree_sort(
    arr: List[int],
) -> Tuple[int, List[Tuple[int, int]], List[int]]:
    a = list(arr)
    n = len(a)
    moves: List[Tuple[int, int]] = []

    if n <= 1:
        return 0, moves, a

    def adjacency_score(s: Tuple[int, ...] | List[int]) -> int:
        score = 0
        if s[0] == 1:
            score += 1
        if s[-1] == n:
            score += 1
        for i in range(n - 1):
            if abs(s[i] - s[i + 1]) == 1:
                score += 1
        return score

    def calc_gain(s: List[int], i: int, j: int) -> int:
        old_adj = 0
        if i == 0 and s[0] == 1:
            old_adj += 1
        if j == n - 1 and s[n - 1] == n:
            old_adj += 1
        if i > 0 and abs(s[i - 1] - s[i]) == 1:
            old_adj += 1
        if j < n - 1 and abs(s[j] - s[j + 1]) == 1:
            old_adj += 1

        new_adj = 0
        if i == 0 and s[j] == 1:
            new_adj += 1
        if j == n - 1 and s[i] == n:
            new_adj += 1
        if i > 0 and abs(s[i - 1] - s[j]) == 1:
            new_adj += 1
        if j < n - 1 and abs(s[i] - s[j + 1]) == 1:
            new_adj += 1

        return new_adj - old_adj

    def max_strip_info(s: List[int]) -> Tuple[int, int]:
        best_len = 1
        best_unfold_cost = 0
        i = 0
        while i < n:
            j = i
            if j + 1 < n and abs(s[j + 1] - s[j]) == 1:
                step = s[j + 1] - s[j]
                while j + 1 < n and s[j + 1] - s[j] == step:
                    j += 1
                length = j - i + 1
                unfold_cost = 0 if step == 1 else 1
                if (length, -unfold_cost) > (best_len, -best_unfold_cost):
                    best_len = length
                    best_unfold_cost = unfold_cost
            i = j + 1
        return best_len, best_unfold_cost

    def get_block(s: List[int], idx: int, l: int, r: int) -> Tuple[int, int]:
        bs, be = idx, idx
        if bs - 1 >= l and abs(s[bs - 1] - s[bs]) == 1:
            step = s[bs - 1] - s[bs]
            while bs - 1 >= l and s[bs - 1] - s[bs] == step:
                bs -= 1

        if be + 1 <= r and abs(s[be + 1] - s[be]) == 1:
            if bs < idx:
                expected_step = s[idx] - s[idx - 1]
                if s[be + 1] - s[be] == expected_step:
                    while be + 1 <= r and s[be + 1] - s[be] == expected_step:
                        be += 1
            else:
                step = s[be + 1] - s[be]
                while be + 1 <= r and s[be + 1] - s[be] == step:
                    be += 1

        return bs, be

    def step_once(
        state: Tuple[int, ...] | List[int], mode: int, l: int, r: int
    ) -> Tuple[List[int], Optional[Tuple[int, int]]]:
        if l >= r:
            return list(state), None

        s = list(state)

        # Branch 0: Max block
        if mode == 0:
            max_idx = max(range(l, r + 1), key=lambda i: s[i])
            bs, be = get_block(s, max_idx, l, r)

            if be == r and s[r] != s[max_idx]:
                s[bs : be + 1] = reversed(s[bs : be + 1])
                return s, (bs, be)

            if bs == r:
                return s, None

            best_end = r
            best_gain = -999
            for end in range(r, be - 1, -1):
                if bs == end:
                    continue
                g = calc_gain(s, bs, end)
                if g > best_gain:
                    best_gain = g
                    best_end = end

            if bs == best_end:
                return s, None

            s[bs : best_end + 1] = reversed(s[bs : best_end + 1])
            return s, (bs, best_end)

        # Branch 1: Min block
        elif mode == 1:
            min_idx = min(range(l, r + 1), key=lambda i: s[i])
            bs, be = get_block(s, min_idx, l, r)

            if bs == l and s[l] != s[min_idx]:
                s[bs : be + 1] = reversed(s[bs : be + 1])
                return s, (bs, be)

            if be == l:
                return s, None

            best_start = l
            best_gain = -999
            for start in range(l, bs + 1):
                if start == be:
                    continue
                g = calc_gain(s, start, be)
                if g > best_gain:
                    best_gain = g
                    best_start = start

            if best_start == be:
                return s, None

            s[best_start : be + 1] = reversed(s[best_start : be + 1])
            return s, (best_start, be)

        # Branch 2: Middle merge
        else:
            pos = [0] * (n + 1)
            for idx in range(l, r + 1):
                pos[s[idx]] = idx

            starts = [l]
            ends = set()
            for idx in range(l, r):
                if abs(s[idx + 1] - s[idx]) != 1:
                    ends.add(idx)
                    starts.append(idx + 1)
            ends.add(r)

            candidate_pairs = set()
            for i in starts:
                if i == 0 and pos[1] in ends and i < pos[1]:
                    candidate_pairs.add((i, pos[1]))
                if i > 0:
                    left_val = s[i - 1]
                    for target in (left_val - 1, left_val + 1):
                        if 1 <= target <= n:
                            j = pos[target]
                            if i < j <= r and j in ends:
                                candidate_pairs.add((i, j))

            for j in ends:
                if j == n - 1 and pos[n] in starts and pos[n] < j:
                    candidate_pairs.add((pos[n], j))
                if j < n - 1:
                    right_val = s[j + 1]
                    for target in (right_val - 1, right_val + 1):
                        if 1 <= target <= n:
                            i = pos[target]
                            if l <= i < j and i in starts:
                                candidate_pairs.add((i, j))

            best_mv = None
            best_score = (-1, -1, -1)

            for i, j in sorted(candidate_pairs):
                gain = calc_gain(s, i, j)
                if gain <= 0:
                    continue
                nxt = s[:i] + s[i : j + 1][::-1] + s[j + 1 :]
                blk_len, unfold_cost = max_strip_info(nxt)
                sc = (gain, blk_len, -unfold_cost)
                if sc > best_score:
                    best_score = sc
                    best_mv = (i, j)

            if best_mv is None:
                return s, None

            i, j = best_mv
            s[i : j + 1] = reversed(s[i : j + 1])
            return s, (i, j)

    def get_bounds(s: Tuple[int, ...] | List[int]) -> Tuple[int, int]:
        l = 0
        while l < n and s[l] == l + 1:
            l += 1
        r = n - 1
        while r >= 0 and s[r] == r + 1:
            r -= 1
        return l, r

    memo: Dict[Tuple[Tuple[int, ...], int], Tuple[float, float, float]] = {}

    def simulate_tree(
        t_state: Tuple[int, ...], remain_depth: int, visited_local: set
    ) -> Tuple[float, float, float]:
        l, r = get_bounds(t_state)
        if l >= r:
            return (0, -remain_depth, -adjacency_score(t_state))

        if remain_depth == 0:
            return (0, 0, -adjacency_score(t_state))

        key = (t_state, remain_depth)
        if key in memo:
            return memo[key]

        best_res = (float("inf"), float("inf"), float("inf"))
        for mode in (0, 1, 2):
            nxt, mv = step_once(t_state, mode, l, r)
            if mv is None:
                continue
            t_nxt = tuple(nxt)
            if t_nxt in visited_local:
                continue
            sub_flips, sub_bonus, sub_adj = simulate_tree(
                t_nxt, remain_depth - 1, visited_local | {t_nxt}
            )
            res = (1 + sub_flips, sub_bonus, sub_adj)
            if res < best_res:
                best_res = res

        if best_res[0] == float("inf"):
            res_final = (0, 0, -adjacency_score(t_state))
        else:
            res_final = best_res

        memo[key] = res_final
        return res_final

    visited = {tuple(a)}

    for _ in range(2 * n):
        l, r = get_bounds(a)
        if l >= r:
            break

        t_a = tuple(a)
        candidates = []
        for mode in (0, 1, 2):
            nxt, mv = step_once(t_a, mode, l, r)
            if mv is not None:
                t_nxt = tuple(nxt)
                if t_nxt not in visited:
                    sub_flips, sub_bonus, sub_adj = simulate_tree(
                        t_nxt, remain_depth=2, visited_local={t_a, t_nxt}
                    )
                    sc = (1 + sub_flips, sub_bonus, sub_adj)
                    candidates.append((sc, mode, nxt, mv))

        if candidates:
            candidates.sort(key=lambda x: x[0])
            _, _, nxt, mv = candidates[0]
        else:
            # Fallback
            best_fb = None
            best_sc = (-1, -1)
            for i in range(l, r):
                for j in range(i + 1, r + 1):
                    cand = a[:i] + a[i : j + 1][::-1] + a[j + 1 :]
                    if tuple(cand) not in visited:
                        sc = (
                            adjacency_score(cand),
                            sum(1 for k in range(n) if cand[k] == k + 1),
                        )
                        if sc > best_sc:
                            best_sc = sc
                            best_fb = (cand, (i, j))
            if best_fb is None:
                break
            nxt, mv = best_fb

        a = nxt
        moves.append(mv)
        visited.add(tuple(a))

    return len(moves), moves, a
