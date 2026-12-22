import gc
import math
import random
import statistics
import time
import tracemalloc
import os
import platform
from typing import Callable, List, Optional

from gss_sort import gss_sort


class OpCounter:
    comparisons: int = 0

    @classmethod
    def reset(cls) -> None:
        cls.comparisons = 0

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

def generate_data(n: int, pattern: str, seed: int) -> List[int]:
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

def _measure_case(sort_fn: Callable[[list], None], raw_data: List[int], runs: int) -> tuple[float, float, int, float]:
    expected = sorted(raw_data)
    tracked = [TrackedInt(x) for x in raw_data]
    OpCounter.reset()

    tracemalloc.start()
    ret = sort_fn(tracked)
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    if ret is not None:
        raise TypeError('target_sort must sort in-place and return None.')
    if [x.val for x in tracked] != expected:
        raise AssertionError(f'Sorting mismatch (N={len(raw_data)})')

    comps = OpCounter.comparisons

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
    min_ms = min(times_ms)
    return med_ms, min_ms, comps, peak_mem / 1024

def run_benchmark(sort_fn: Callable[[list], None], sizes: List[int], runs: int = 5) -> None:
    if not sizes:
        raise ValueError('sizes list cannot be empty.')

    mid_n = sizes[(len(sizes) - 1) // 2]
    edge_patterns = ['Sorted', 'Reversed', 'NearlySorted', 'ManyDups', 'Sawtooth']
    seed = 42
	
    print(f'=== Sorting Benchmark ===\n')
    print(f"OS      : {platform.platform()} ({platform.machine()})")
    print(f"CPU     : {platform.processor() or 'Unknown'} (Cores: {os.cpu_count()})")
    print(f"Python  : {platform.python_implementation()} {platform.python_version()}")
    print(f"Config  : Seed={seed}, Runs={runs}\n")

    print('>>> [1] Random Scaling & Complexity <<<')
    h1 = f"{'N':>6} | {'Median(ms)':>10} | {'Min(ms)':>9} | {'Comparisons':>13} | {'PeakMem(KB)':>11} | {'Empirical O(N^k)':>16}"
    print(h1)
    print('-' * len(h1))

    prev_n: Optional[int] = None
    prev_comps: Optional[int] = None

    for n in sizes:
        raw_data = generate_data(n, 'Random', seed)
        med_ms, min_ms, comps, mem_kb = _measure_case(sort_fn, raw_data, runs)

        if prev_n is not None and prev_comps and prev_comps > 0 and comps > 0:
            k = math.log(comps / prev_comps) / math.log(n / prev_n)
            order_str = f'O(N^{k:.2f})'
        else:
            order_str = '-'

        print(f'{n:>6} | {med_ms:>10.3f} | {min_ms:>9.3f} | {comps:>13,d} | {mem_kb:>10.1f} | {order_str:>16}')
        prev_n, prev_comps = n, comps

    print(f'\n>>> [2] Edge Patterns (Fixed N = {mid_n}) <<<')
    h2 = f"{'Pattern':<14} | {'Median(ms)':>10} | {'Min(ms)':>9} | {'Comparisons':>13} | {'PeakMem(KB)':>11}"
    print(h2)
    print('-' * len(h2))

    for pat in edge_patterns:
        raw_data = generate_data(mid_n, pat, seed)
        med_ms, min_ms, comps, mem_kb = _measure_case(sort_fn, raw_data, runs)
        print(f'{pat:<14} | {med_ms:>10.3f} | {min_ms:>9.3f} | {comps:>13,d} | {mem_kb:>10.1f}')


if __name__ == '__main__':
    run_benchmark(gss_sort, [10, 100, 1000, 3000], 5)
