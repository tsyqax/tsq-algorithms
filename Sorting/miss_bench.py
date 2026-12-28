import random
import time
import platform
import math
from collections import OrderedDict

class TrackedInt(int):
    def __lt__(self, other):
        TrackedArray.comparisons += 1
        return super().__lt__(other)
    def __gt__(self, other):
        TrackedArray.comparisons += 1
        return super().__gt__(other)
    def __le__(self, other):
        TrackedArray.comparisons += 1
        return super().__le__(other)
    def __ge__(self, other):
        TrackedArray.comparisons += 1
        return super().__ge__(other)


class TrackedArray:
    comparisons = 0
    writes = 0
    mem_accesses = 0
    cache_misses = 0

    LINE_ELEMS = 16
    MAX_LINES = 128
    _cache = OrderedDict()

    def __init__(self, data):
        self._data = [TrackedInt(x) for x in data]

    @classmethod
    def reset_stats(cls):
        cls.comparisons = 0
        cls.writes = 0
        cls.mem_accesses = 0
        cls.cache_misses = 0
        cls._cache.clear()

    @classmethod
    def _access_addr(cls, idx: int):
        cls.mem_accesses += 1
        line_id = idx // cls.LINE_ELEMS
        if line_id in cls._cache:
            cls._cache.move_to_end(line_id)
        else:
            cls.cache_misses += 1
            if len(cls._cache) >= cls.MAX_LINES:
                cls._cache.popitem(last=False)
            cls._cache[line_id] = True

    def __len__(self):
        return len(self._data)
		
    def __getitem__(self, idx):
        if isinstance(idx, slice):
            for i in range(*idx.indices(len(self._data))):
                self._access_addr(i)
            return self._data[idx]
        self._access_addr(idx)
        return self._data[idx]

    def __setitem__(self, idx, val):
        if isinstance(idx, slice):
            indices = range(*idx.indices(len(self._data)))
            wrapped_vals = [
                v if isinstance(v, TrackedInt) else TrackedInt(v) for v in val
            ]
            for i in indices:
                self._access_addr(i)
            TrackedArray.writes += len(indices)
            self._data[idx] = wrapped_vals
            return

        self._access_addr(idx)
        TrackedArray.writes += 1
        self._data[idx] = val if isinstance(val, TrackedInt) else TrackedInt(val)

def run_benchmark(sort_fn, name: str = None, sizes=(100, 1000, 5000, 10000), runs=3, seed=42):
    algo_name = name or sort_fn.__name__

    print("====================================================================================")
    print(f" Sorting & Cache Locality Benchmark ({algo_name})")
    print("====================================================================================")
    print(f"OS      : {platform.system()}-{platform.release()} ({platform.machine()})")
    print(f"Python  : CPython {platform.python_version()}")
    print(f"Config  : Seed={seed}, Runs={runs}, CacheLine=64B (16 elems), L1_Sim=8KB (128 lines)")
    print()
    print(">>> [1] Random Scaling, Complexity & Cache Miss Rate <<<")
    print("     N |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%) | Cmp O(N^k)")
    print("-" * 84)

    prev_n, prev_cmp = None, None

    for n in sizes:
        rng = random.Random(seed)
        raw_times = []
        tot_cmp = tot_wrt = tot_miss = tot_acc = 0

        for _ in range(runs):
            base = [rng.randint(0, n * 10) for _ in range(n)]

            raw_arr = list(base)
            t0 = time.perf_counter()
            sort_fn(raw_arr)
            t1 = time.perf_counter()
            raw_times.append((t1 - t0) * 1000.0)
            assert raw_arr == sorted(base), f"{algo_name} sort fail"

            TrackedArray.reset_stats()
            t_arr = TrackedArray(base)
            sort_fn(t_arr)
            tot_cmp += TrackedArray.comparisons
            tot_wrt += TrackedArray.writes
            tot_miss += TrackedArray.cache_misses
            tot_acc += TrackedArray.mem_accesses

        avg_time = sum(raw_times) / runs
        avg_cmp = tot_cmp // runs
        avg_wrt = tot_wrt // runs
        miss_rate = (tot_miss / tot_acc * 100.0) if tot_acc > 0 else 0.0

        if prev_n is not None and prev_cmp > 0:
            k_cmp = math.log(avg_cmp / prev_cmp) / math.log(n / prev_n)
            cmp_order = f"O(N^{k_cmp:.2f})"
        else:
            cmp_order = "-"

        print(f"{n:6d} | {avg_time:12.3f} | {avg_cmp:12,d} | {avg_wrt:11,d} | {miss_rate:9.2f}% | {cmp_order:>10}")
        prev_n, prev_cmp = n, avg_cmp

    print()
    print(">>> [2] Edge Patterns Cache & Ops Check (Fixed N = 500) <<<")
    print("Pattern        |  RawTime(ms) |  Comparisons |      Writes | L1 Miss(%)")
    print("-" * 74)

    n_edge = 500
    rng = random.Random(seed)
    patterns = {
        "Sorted": list(range(n_edge)),
        "Reversed": list(range(n_edge - 1, -1, -1)),
        "NearlySorted": [i + (rng.choice([-2, -1, 0, 1, 2]) if rng.random() < 0.1 else 0) for i in range(n_edge)],
        "ManyDups": [rng.randint(0, 15) for _ in range(n_edge)],
        "Sawtooth": [i % 64 for i in range(n_edge)],
    }

    for pat_name, base in patterns.items():
        raw_arr = list(base)
        t0 = time.perf_counter()
        sort_fn(raw_arr)
        t1 = time.perf_counter()
        raw_ms = (t1 - t0) * 1000.0

        TrackedArray.reset_stats()
        t_arr = TrackedArray(base)
        sort_fn(t_arr)
        miss_rate = (TrackedArray.cache_misses / TrackedArray.mem_accesses * 100.0)

        print(f"{pat_name:<14} | {raw_ms:12.3f} | {TrackedArray.comparisons:12,d} | {TrackedArray.writes:11,d} | {miss_rate:9.2f}%")
    print("\n")

if __name__ == '__main__':
    target_sort = None
    run_benchmark(target_sort, sizes=[10, 100, 500, 1000], runs=5, seed=42)
