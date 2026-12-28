import random
import time

class PivotInt(int):
    comp_count = 0

    def __lt__(self, other):
        PivotInt.comp_count += 1
        return super().__lt__(other)

    def __le__(self, other):
        PivotInt.comp_count += 1
        return super().__le__(other)

    def __gt__(self, other):
        PivotInt.comp_count += 1
        return super().__gt__(other)

    def __ge__(self, other):
        PivotInt.comp_count += 1
        return super().__ge__(other)


def std_random_pivot(arr, low, high):
    _std_rng = random.Random(42)
    return arr[_std_rng.randint(low, high)]

def _mo3_vals(v1, v2, v3):
    if (v1 < v2) == (v2 < v3):
        return v2
    if (v1 < v3) == (v3 < v2):
        return v3
    return v1

def fixed_mo3(arr, low, high):
    return _mo3_vals(arr[low], arr[(low + high) // 2], arr[high])

def fixed_mo5(arr, low, high):
    n = high - low + 1
    step = n // 4
    v1, v2, v3, v4, v5 = (
        arr[low],
        arr[low + step],
        arr[low + n // 2],
        arr[high - step],
        arr[high],
    )
    if v1 > v2: v1, v2 = v2, v1
    if v3 > v4: v3, v4 = v4, v3
    if v1 > v3:
        v1, v3 = v3, v1
        v2, v4 = v4, v2
    v1 = v5
    if v1 > v2: v1, v2 = v2, v1
    if v1 > v3:
        return v1 if v1 < v4 else v4
    return v3 if v3 < v2 else v2

def tukeys_ninther(arr, low, high):
    n = high - low + 1
    step = n // 8
    m1 = _mo3_vals(arr[low], arr[low + step], arr[low + 2 * step])
    m2 = _mo3_vals(arr[low + 3 * step], arr[low + n // 2], arr[high - 3 * step])
    m3 = _mo3_vals(arr[high - 2 * step], arr[high - step], arr[high])
    return _mo3_vals(m1, m2, m3)


from hmp_family import hmp_plus, hmp3, hmp5, hmp7, hmp15

def run_hoare_partition(arr, low, high, pivot_val):
    i, j, swaps = low - 1, high + 1, 0
    while True:
        i += 1
        while arr[i] < pivot_val:
            i += 1
        j -= 1
        while arr[j] > pivot_val:
            j -= 1
        if i >= j:
            return j, swaps
        arr[i], arr[j] = arr[j], arr[i]
        swaps += 1

def generate_patterns(n: int, seed: int) -> dict:
    rng = random.Random(seed)
    half = n // 2
    return {
        "Random": [rng.randint(0, n * 10) for _ in range(n)],
        "OrganPipe": list(range(half)) + list(range(n - half - 1, -1, -1)),
        "Sawtooth": [i % max(2, n // 10) for i in range(n)],
        "ManyDups": [rng.choice([10, 20, 30, 40, 50]) for _ in range(n)],
    }

def run_pivot_matchups(n: int = 1000, runs: int = 30, depth: int = 3):
    matchups = [
        ("[Match 1]", [
            ("Std_Random (1)", lambda a, l, h, tc, ts: std_random_pivot(a, l, h)),
            ("hmp_plus   (5)", lambda a, l, h, tc, ts: hmp_plus(a, l, h, depth, None)),
        ]),
        ("[Match 2]", [
            ("Fixed_Mo3  (3)", lambda a, l, h, tc, ts: fixed_mo3(a, l, h)),
            ("hmp3       (3)", lambda a, l, h, tc, ts: hmp3(a, l, h, depth, tc, ts)),
        ]),
        ("[Match 3]", [
            ("Fixed_Mo5  (5)", lambda a, l, h, tc, ts: fixed_mo5(a, l, h)),
            ("hmp5       (5)", lambda a, l, h, tc, ts: hmp5(a, l, h, depth)),
        ]),
        ("[Match 4]", [
            ("Ninther    (9)", lambda a, l, h, tc, ts: tukeys_ninther(a, l, h)),
            ("hmp7       (7)", lambda a, l, h, tc, ts: hmp7(a, l, h, depth, tc, ts)),
            ("hmp15     (15)", lambda a, l, h, tc, ts: hmp15(a, l, h, depth, tc, ts)),
        ]),
    ]
	
    seed = 64
    print(f"=== Pivot Head-to-Head Matchup (N={n}, Runs={runs}, Depth={depth}, seed={seed}) ===")

    patterns = list(generate_patterns(n, seed).keys())
    for pat_name in patterns:
        print(f"\n>>> Pattern: {pat_name} <<<")
        print(f"{'Match / Logic':<18} | {'Time(us)':>8} | {'PivCmp':>6} | {'Swaps':>6} | {'AvgBal':>6} | {'WstBal':>6}")
        print("-" * 66)

        for match_title, contenders in matchups:
            print(f"-- {match_title} --")
            for name, caller in contenders:
                tot_ns, tot_cmp, tot_swp, tot_bal = 0, 0, 0, 0.0
                worst_bal = 1.0
                sim_comp = n * depth
                sim_swap = (n // 2) * depth

                for r in range(runs):
                    raw = generate_patterns(n, 1000 + r)[pat_name]
                    arr = [PivotInt(x) for x in raw]
                    low, high = 0, n - 1

                    PivotInt.comp_count = 0
                    t0 = time.perf_counter_ns()
                    piv = caller(arr, low, high, sim_comp, sim_swap)
                    t1 = time.perf_counter_ns()

                    pcmp = PivotInt.comp_count
                    split, swp = run_hoare_partition(arr, low, high, piv)
                    bal = min(split - low + 1, n - (split - low + 1)) / n

                    tot_ns += (t1 - t0)
                    tot_cmp += pcmp
                    tot_swp += swp
                    tot_bal += bal
                    if bal < worst_bal:
                        worst_bal = bal

                    sim_comp += pcmp + n
                    sim_swap += swp

                print(
                    f"  {name:<16} | {(tot_ns/runs)/1000:8.2f} | {tot_cmp/runs:6.1f} | "
                    f"{tot_swp/runs:6.1f} | {tot_bal/runs:6.3f} | {worst_bal:6.3f}"
                )

if __name__ == "__main__":
    run_pivot_matchups(n=1000, runs=30, depth=3)
