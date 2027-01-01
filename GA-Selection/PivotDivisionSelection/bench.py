import os
import platform
import sys
import time
import numpy as np


class SelectionBench:
    def __init__(self, pop_size=100, seed=42):
        self.pop_size = pop_size
        self.seed = seed
        self.rng = np.random.default_rng(seed)
        self.scenarios = self._build_scenarios()

    def _build_scenarios(self):
        n = self.pop_size
        return {
            "uniform": np.linspace(1.0, 100.0, n),
            "super_ind": np.array([10000.0] + [1.0] * (n - 1)),
            "flat": np.linspace(99.0, 99.9, n),
            "ties": np.repeat(np.arange(1, 11, dtype=float), n // 10),
        }

    def print_header_info(self, iterations, trials, max_gen):
        cpu_name = platform.processor() or platform.machine()
        params = (
            f"Seed={self.seed} | N={self.pop_size} | "
            f"Iters={iterations} | Trials={trials} (max_gen={max_gen})"
        )
        info = [
            ("OS / Arch", f"{platform.system()} {platform.release()} ({platform.machine()})"),
            ("CPU", f"{cpu_name} ({os.cpu_count()} logical cores)"),
            ("Python / NumPy", f"{sys.version.split()[0]} / {np.__version__}"),
            ("Parameters", params),
        ]
        width = 82
        print("=" * width)
        print("BENCHMARK CONFIGURATION & ENVIRONMENT")
        print("-" * width)
        for key, val in info:
            print(f"{key:<16}: {val}")
        print("=" * width)
        print()


    def measure_static(self, select_fn, fitness, iterations=1000):
        n = len(fitness)
        unique_ratios = np.empty(iterations)
        top1_counts = np.empty(iterations)
        best_idx = np.argmax(fitness)

        for _ in range(min(50, iterations)):
            select_fn(fitness, n, self.rng)

        t0 = time.perf_counter()
        for _ in range(iterations):
            select_fn(fitness, n, self.rng)
        elapsed = time.perf_counter() - t0

        for i in range(iterations):
            selected = select_fn(fitness, n, self.rng)
            unique_ratios[i] = len(np.unique(selected)) / n
            top1_counts[i] = np.sum(selected == best_idx) / n

        return {
            "time_ms": elapsed * 1000,
            "diversity": float(np.mean(unique_ratios)),
            "top1_share": float(np.mean(top1_counts)),
        }

    def measure_takeover(self, select_fn, fitness, trials=100, max_gen=500):
        n = len(fitness)
        best_val = np.max(fitness)
        gens = np.empty(trials)

        for t in range(trials):
            curr = fitness.copy()
            g = 0
            while np.min(curr) < best_val and g < max_gen:
                idx = select_fn(curr, n, self.rng)
                curr = curr[idx]
                g += 1
            gens[t] = g

        return {
            "takeover_mean": float(np.mean(gens)),
            "takeover_std": float(np.std(gens)),
        }

    def run(self, methods: dict, iterations=1000, trials=100, max_gen=500):
        self.print_header_info(iterations, trials, max_gen)

        header = (
            f"{'Scenario':<12} | {'Method':<14} | {'Time(ms)':>9} | "
            f"{'Diversity':>9} | {'Top1(%)':>8} | {'Takeover(gen)':>15}"
        )
        print(header)
        print("-" * len(header))

        for sc_name, fitness in self.scenarios.items():
            for m_name, fn in methods.items():
                st = self.measure_static(fn, fitness, iterations)
                tk = self.measure_takeover(fn, fitness, trials, max_gen)

                tk_str = f"{tk['takeover_mean']:6.1f} ± {tk['takeover_std']:4.1f}"
                print(
                    f"{sc_name:<12} | {m_name:<14} | {st['time_ms']:9.2f} | "
                    f"{st['diversity']:9.3f} | {st['top1_share']*100:7.1f}% | {tk_str:>15}"
                )
            print("-" * len(header))


# Target Selection Algorithms
def roulette_wheel(fitness, k, rng):
    total = np.sum(fitness)
    probs = fitness / total if total > 0 else np.ones_like(fitness) / len(fitness)
    return rng.choice(len(fitness), size=k, replace=True, p=probs)


def tournament_k3(fitness, k, rng):
    n = len(fitness)
    candidates = rng.integers(0, n, size=(k, 3))
    winners = np.argmax(fitness[candidates], axis=1)
    return candidates[np.arange(k), winners]


def rank_linear(fitness, k, rng):
    n = len(fitness)
    ranks = np.argsort(np.argsort(fitness)) + 1
    probs = ranks / np.sum(ranks)
    return rng.choice(n, size=k, replace=True, p=probs)


from pds_with_numpy import pds_selection, pds_multi_pivot_selection

if __name__ == "__main__":
    bench = SelectionBench(pop_size=5000, seed=4300)
    methods = {
        "Roulette": roulette_wheel,
        "Tournament_3": tournament_k3,
        "Rank_Linear": rank_linear,
        "PDS": pds_selection,
        "PDS(multi)": pds_multi_pivot_selection,
    }
    bench.run(methods, iterations=1000, trials=30, max_gen=500)
