import math
import platform
import random
import sys
import time
from typing import Callable, Dict, List

from TryThreeTree import reversal_sort
from baselines import (
    breakpoint_greedy_20,
    exact_bfs_moves,
    generate_instance_suite,
    kececioglu_sankoff_175,
)


def print_environment_info(seed: int) -> None:
    print("=" * 76)
    print(" EXPERIMENTAL ALGORITHMICS BENCHMARK SUITE: TryThreeTree (3T)")
    print("=" * 76)
    print(f" - Python Version : {sys.version.split()[0]}")
    print(f" - OS / Platform  : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f" - Random Seed    : {seed}")
    print("=" * 76)


def exp1_exact_ratio_comparison(n: int = 10, trials: int = 100, seed: int = 42) -> None:
    rng = random.Random(seed)
    base = list(range(1, n + 1))

    algos: Dict[str, Callable[[List[int]], int]] = {
        "TryThreeTree (3T)": lambda x: reversal_sort(x)[0],
        "KS-1.75 Approx": kececioglu_sankoff_175,
        "Greedy-2.0 Approx": breakpoint_greedy_20,
    }

    stats = {
        name: {"moves": 0, "opt_match": 0, "sum_ratio": 0.0, "max_ratio": 0.0, "time": 0.0}
        for name in algos
    }
    total_opt = 0

    for _ in range(trials):
        arr = base[:]
        rng.shuffle(arr)
        opt = exact_bfs_moves(arr)
        total_opt += opt

        for name, fn in algos.items():
            t0 = time.perf_counter()
            mv = fn(arr)
            dt = time.perf_counter() - t0

            ratio = (mv / opt) if opt > 0 else 1.0
            stats[name]["moves"] += mv
            stats[name]["sum_ratio"] += ratio
            stats[name]["max_ratio"] = max(stats[name]["max_ratio"], ratio)
            stats[name]["time"] += dt
            if mv == opt:
                stats[name]["opt_match"] += 1

    print(f"\n[EXP 1] Exact Optimality & Approximation Ratio (n={n}, trials={trials}, OPT avg={total_opt/trials:.2f})")
    print("-" * 76)
    print(f"{'Algorithm':<20} | {'Opt Match':>10} | {'Avg Moves':>9} | {'Avg Ratio':>9} | {'Max Ratio':>9} | {'Avg Time':>9}")
    print("-" * 76)
    for name, st in stats.items():
        match_pct = f"{st['opt_match'] / trials * 100:5.1f}%"
        avg_mv = f"{st['moves'] / trials:6.2f}"
        avg_rt = f"{st['sum_ratio'] / trials:6.3f}x"
        max_rt = f"{st['max_ratio']:6.3f}x"
        avg_ms = f"{(st['time'] / trials) * 1000:6.2f}ms"
        print(f"{name:<20} | {match_pct:>10} | {avg_mv:>9} | {avg_rt:>9} | {max_rt:>9} | {avg_ms:>9}")
    print("-" * 76)


def exp2_instance_diversity_comparison(n: int = 30, seed: int = 42) -> None:
    suite = generate_instance_suite(n=n, seed=seed)
    algos: Dict[str, Callable[[List[int]], int]] = {
        "3T (Mine)": lambda x: reversal_sort(x)[0],
        "KS-1.75": kececioglu_sankoff_175,
        "Greedy-2.0": breakpoint_greedy_20,
    }

    print(f"\n[EXP 2] Diverse Input Distributions & Structural Traps (n={n})")
    print("-" * 76)
    print(f"{'Distribution':<22} | {'3T Moves':>10} | {'KS-1.75':>10} | {'Greedy-2.0':>10} | {'3T vs KS':>10}")
    print("-" * 76)

    for dist_name, instances in suite.items():
        avgs = {}
        for name, fn in algos.items():
            total_mv = sum(fn(inst) for inst in instances)
            avgs[name] = total_mv / len(instances)

        diff = avgs["3T (Mine)"] - avgs["KS-1.75"]
        diff_str = f"{diff:+6.2f}"
        print(
            f"{dist_name:<22} | {avgs['3T (Mine)']:10.2f} | {avgs['KS-1.75']:10.2f} | {avgs['Greedy-2.0']:10.2f} | {diff_str:>10}"
        )
    print("-" * 76)


def exp3_empirical_scaling(sizes: List[int] = [10, 20, 40, 80, 160], trials: int = 10, seed: int = 42) -> None:
    rng = random.Random(seed)
    print(f"\n[EXP 3] Empirical Time Scaling Analysis (trials={trials} per size)")
    print("-" * 76)
    print(f"{'Size (n)':<10} | {'Avg Moves':>10} | {'Avg Time (ms)':>14} | {'Time Ratio':>11} | {'Empirical O(n^k)':>16}")
    print("-" * 76)

    prev_time = None
    prev_n = None

    for n in sizes:
        instances = []
        for _ in range(trials):
            arr = list(range(1, n + 1))
            rng.shuffle(arr)
            instances.append(arr)

        total_mv = 0
        t0 = time.perf_counter()
        for arr in instances:
            mv, _, _ = reversal_sort(arr)
            total_mv += mv
        avg_ms = ((time.perf_counter() - t0) / trials) * 1000.0

        if prev_time is not None and prev_n is not None and prev_time > 0:
            ratio = avg_ms / prev_time
            slope = math.log(ratio) / math.log(n / prev_n)
            ratio_str = f"{ratio:6.2f}x"
            slope_str = f"O(n^{slope:.2f})"
        else:
            ratio_str = "-"
            slope_str = "-"

        print(f"{n:<10} | {total_mv / trials:10.2f} | {avg_ms:14.2f} | {ratio_str:>11} | {slope_str:>16}")
        prev_time = avg_ms
        prev_n = n

    print("-" * 76)


if __name__ == "__main__":
    SEED = 42
    print_environment_info(seed=SEED)
    exp1_exact_ratio_comparison(n=10, trials=100, seed=SEED)
    exp2_instance_diversity_comparison(n=30, seed=SEED)
    exp3_empirical_scaling(sizes=[10, 20, 40, 80, 160], trials=10, seed=SEED)
