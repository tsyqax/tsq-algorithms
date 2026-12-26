import gc
import math
import os
import platform
import random
import statistics
import time
import sys
import tracemalloc
from typing import Callable, List, Optional, Tuple

class OpCounter:
    comparisons: int = 0
    writes: int = 0

    @classmethod
    def reset(cls) -> None:
        cls.comparisons = 0
        cls.writes = 0


class TrackedInt:
    __slots__ = ('val',)

    def __init__(self, val: int) -> None:
        self.val = val

    def __lt__(self, other: 'TrackedInt') -> bool:
        OpCounter.comparisons += 1
        return self.val < other.val

    def __le__(self, other: 'TrackedInt') -> bool:
        OpCounter.comparisons += 1
        return self.val <= other.val

    def __gt__(self, other: 'TrackedInt') -> bool:
        OpCounter.comparisons += 1
        return self.val > other.val

    def __ge__(self, other: 'TrackedInt') -> bool:
        OpCounter.comparisons += 1
        return self.val >= other.val

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TrackedInt):
            return NotImplemented
        return self.val == other.val


class TrackedList(list):
    def __setitem__(self, index, value) -> None:
        if isinstance(index, slice):
            vals = list(value)
            OpCounter.writes += len(vals)
            super().__setitem__(index, vals)
        else:
            OpCounter.writes += 1
            super().__setitem__(index, value)

    def append(self, value) -> None:
        OpCounter.writes += 1
        super().append(value)

    def extend(self, values) -> None:
        vals = list(values)
        OpCounter.writes += len(vals)
        super().extend(vals)


def generate_data(n: int, pattern: str, seed: int = 42) -> List[int]:
    rng = random.Random(seed)
    if pattern == 'Random':
        return [rng.randint(0, n * 10) for _ in range(n)]
    if pattern == 'Sorted':
        return list(range(n))
    if pattern == 'Reversed':
        return list(range(n - 1, -1, -1))
    if pattern == 'NearlySorted':
        arr = list(range(n))
        for _ in range(max(1, n // 100)):
            i, j = rng.randrange(n), rng.randrange(n)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    if pattern == 'ManyDups':
        return [rng.randint(0, 9) for _ in range(n)]
    if pattern == 'Sawtooth':
        wave = max(1, n // 10)
        return [i % wave for i in range(n)]
    raise ValueError(f'Unknown pattern: {pattern}')


def _measure_case(sort_fn: Callable[[list], None], raw_data: List[int], runs: int) -> Tuple[float, int, int, float]:
    expected = sorted(raw_data)
    tracked = TrackedList(TrackedInt(x) for x in raw_data)
    OpCounter.reset()

    tracemalloc.start()
    ret = sort_fn(tracked)
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    if ret is not None:
        raise TypeError('sort_fn must sort in-place and return None.')
    if [x.val for x in tracked] != expected:
        raise AssertionError(f'Sorting mismatch (N={len(raw_data)})')

    comps = OpCounter.comparisons
    writes = OpCounter.writes

    sort_fn(raw_data.copy())
    times_ms: List[float] = []
    gc.disable()
    try:
        for _ in range(runs):
            arr_copy = raw_data.copy()
            t0 = time.perf_counter()
            sort_fn(arr_copy)
            t1 = time.perf_counter()
            times_ms.append((t1 - t0) * 1000.0)
    finally:
        gc.enable()

    med_ms = statistics.median(times_ms)
    return med_ms, comps, writes, peak_mem / 1024


def _calc_order(prev_n: Optional[int], prev_ops: Optional[int], n: int, ops: int) -> str:
    if prev_n is not None and prev_ops and prev_ops > 0 and ops > 0:
        k = math.log(ops / prev_ops) / math.log(n / prev_n)
        return f'O(N^{k:.2f})'
    return '-'


def run_benchmark(sort_fn: Callable[[list], None], sizes: List[int], runs: int = 5, seed: int = 42) -> None:
    if not sizes:
        raise ValueError('sizes list cannot be empty.')

    mid_n = sizes[(len(sizes) - 1) // 2]
    edge_patterns = ['Sorted', 'Reversed', 'NearlySorted', 'ManyDups', 'Sawtooth']

    elem_bytes = sys.getsizeof(TrackedInt(0))
    raw_bytes = sys.getsizeof(0)

    print(f'=== Sorting Benchmark  ({sort_fn.__name__}) ===')
    print(f'OS      : {platform.platform()} ({platform.machine()})')
    print(f"CPU     : {platform.processor() or 'Unknown'} (Cores: {os.cpu_count()})")
    print(f'Python  : {platform.python_implementation()} {platform.python_version()}')
    print(f'Config  : Seed={seed}, Runs={runs}')
    print(f'ElemSize: Tracked={elem_bytes}B, Raw={raw_bytes}B')
    print(f'Note    : Writes count tracks primary array mutations only (temp buffer writes excluded)\n')

    print('>>> [1] Random Scaling & Complexity <<<')
    h1 = f"{'N':>6} | {'Time(ms)':>10} | {'Comparisons':>12} | {'Writes':>11} | {'Mem(KB)':>7} | {'Cmp O(N^k)':>10} | {'Wrt O(N^k)':>10}"
    print(h1)
    print('-' * len(h1))

    prev_n: Optional[int] = None
    prev_comps: Optional[int] = None
    prev_writes: Optional[int] = None

    for n in sizes:
        raw_data = generate_data(n, 'Random', seed=seed)
        med_ms, comps, writes, mem_kb = _measure_case(sort_fn, raw_data, runs)

        cmp_order = _calc_order(prev_n, prev_comps, n, comps)
        wrt_order = _calc_order(prev_n, prev_writes, n, writes)

        print(f'{n:>6} | {med_ms:>10.3f} | {comps:>12,d} | {writes:>11,d} | {mem_kb:>7.1f} | {cmp_order:>10} | {wrt_order:>10}')
        prev_n, prev_comps, prev_writes = n, comps, writes

    print(f'\n>>> [2] Edge Patterns (Fixed N = {mid_n}) <<<')
    h2 = f"{'Pattern':<14} | {'Time(ms)':>10} | {'Comparisons':>12} | {'Writes':>11} | {'Mem(KB)':>7}"
    print(h2)
    print('-' * len(h2))

    for pat in edge_patterns:
        raw_data = generate_data(mid_n, pat, seed=seed)
        med_ms, comps, writes, mem_kb = _measure_case(sort_fn, raw_data, runs)
        print(f'{pat:<14} | {med_ms:>10.3f} | {comps:>12,d} | {writes:>11,d} | {mem_kb:>7.1f}')


if __name__ == '__main__':
    target_sort = None
    run_benchmark(target_sort, sizes=[10, 100, 1000, 2000], runs=5, seed=42)
