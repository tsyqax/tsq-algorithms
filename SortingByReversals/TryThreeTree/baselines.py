import random
from typing import Dict, List


def _breakpoints(arr: List[int]) -> int:
    n = len(arr)
    ext = [0] + arr + [n + 1]
    return sum(1 for i in range(n + 1) if abs(ext[i + 1] - ext[i]) != 1)


def breakpoint_greedy_20(arr: List[int]) -> int:
    a = list(arr)
    n = len(a)
    moves = 0

    while True:
        curr_bp = _breakpoints(a)
        if curr_bp == 0:
            break

        best_mv = None
        best_bp = curr_bp
        for i in range(n):
            for j in range(i + 1, n):
                a[i : j + 1] = reversed(a[i : j + 1])
                bp = _breakpoints(a)
                if bp < best_bp:
                    best_bp = bp
                    best_mv = (i, j)
                a[i : j + 1] = reversed(a[i : j + 1])

        if best_mv is None:
            for i in range(n):
                for j in range(i + 1, n):
                    if a[i] > a[j]:
                        best_mv = (i, j)
                        break
                if best_mv:
                    break

        i, j = best_mv
        a[i : j + 1] = reversed(a[i : j + 1])
        moves += 1

    return moves


def kececioglu_sankoff_175(arr: List[int]) -> int:
    a = list(arr)
    n = len(a)
    moves = 0

    def has_decreasing_strip(s: List[int]) -> bool:
        ext = [0] + s + [n + 1]
        i = 0
        while i < len(ext):
            j = i
            while j + 1 < len(ext) and ext[j + 1] - ext[j] == -1:
                j += 1
            if j > i:
                return True
            i = j + 1
        return False

    while True:
        curr_bp = _breakpoints(a)
        if curr_bp == 0:
            break

        best_mv = None
        best_score = (-1, -1)

        for i in range(n):
            for j in range(i + 1, n):
                a[i : j + 1] = reversed(a[i : j + 1])
                bp = _breakpoints(a)
                red = curr_bp - bp
                if red > 0:
                    dec = 1 if has_decreasing_strip(a) else 0
                    sc = (red, dec)
                    if sc > best_score:
                        best_score = sc
                        best_mv = (i, j)
                a[i : j + 1] = reversed(a[i : j + 1])

        if best_mv is None:
            ext = [0] + a + [n + 1]
            i = 1
            while i <= n:
                j = i
                while j + 1 <= n and ext[j + 1] - ext[j] == 1:
                    j += 1
                if j > i:
                    best_mv = (i - 1, j - 1)
                    break
                i = j + 1
            if best_mv is None:
                for i in range(n - 1):
                    if a[i] > a[i + 1]:
                        best_mv = (i, i + 1)
                        break

        i, j = best_mv
        a[i : j + 1] = reversed(a[i : j + 1])
        moves += 1

    return moves


def exact_bfs_moves(arr: List[int]) -> int:
    start = tuple(arr)
    target = tuple(sorted(arr))
    if start == target:
        return 0

    n = len(arr)
    front = {start}
    back = {target}
    visited_f = {start}
    visited_b = {target}
    depth = 0

    while front and back:
        depth += 1
        if len(front) <= len(back):
            nxt_front = set()
            for curr in front:
                for i in range(n):
                    for j in range(i + 1, n):
                        nxt = curr[:i] + curr[i : j + 1][::-1] + curr[j + 1 :]
                        if nxt in visited_b:
                            return depth
                        if nxt not in visited_f:
                            visited_f.add(nxt)
                            nxt_front.add(nxt)
            front = nxt_front
        else:
            nxt_back = set()
            for curr in back:
                for i in range(n):
                    for j in range(i + 1, n):
                        nxt = curr[:i] + curr[i : j + 1][::-1] + curr[j + 1 :]
                        if nxt in visited_f:
                            return depth
                        if nxt not in visited_b:
                            visited_b.add(nxt)
                            nxt_back.add(nxt)
            back = nxt_back
    return -1


def generate_instance_suite(n: int, seed: int = 42) -> Dict[str, List[List[int]]]:
    rng = random.Random(seed)
    suite: Dict[str, List[List[int]]] = {}

    unif = []
    for _ in range(20):
        arr = list(range(1, n + 1))
        rng.shuffle(arr)
        unif.append(arr)
    suite["Uniform_Random (x20)"] = unif

    nearly = []
    for _ in range(20):
        arr = list(range(1, n + 1))
        for _ in range(max(2, n // 5)):
            i, j = sorted(rng.sample(range(n), 2))
            arr[i : j + 1] = reversed(arr[i : j + 1])
        nearly.append(arr)
    suite["Nearly_Sorted (x20)"] = nearly

    suite["Complete_Reverse"] = [list(range(n, 0, -1))]

    blocks = [list(range(i, min(i + 2, n + 1))) for i in range(1, n + 1, 2)]
    suite["False_Strips"] = [[x for b in (blocks[1::2] + blocks[::2]) for x in b]]

    rev_blocks = [b[::-1] for b in blocks]
    suite["Reversed_Strips"] = [
        [x for b in (rev_blocks[1::2] + rev_blocks[::2]) for x in b]
    ]

    gollan = list(range(1, n + 1))
    for i in range(0, n - 2, 2):
        gollan[i : i + 3] = gollan[i : i + 3][::-1]
    suite["Gollan_Chain"] = [gollan]

    hurdle = list(range(1, n + 1))
    step = max(2, n // 5)
    for start in range(0, n - step * 2, step):
        end = min(n, start + step * 2)
        hurdle[start:end] = hurdle[start:end][::-1]
    suite["Overlapping_Hurdles"] = [hurdle]

    return suite
