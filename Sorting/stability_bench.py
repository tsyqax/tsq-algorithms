import random

class StableItem:
    def __init__(self, key, orig_idx):
        self.key = key
        self.orig_idx = orig_idx

    def __lt__(self, other):
        return self.key < other.key

    def __le__(self, other):
        return self.key <= other.key

    def __gt__(self, other):
        return self.key > other.key

    def __ge__(self, other):
        return self.key >= other.key

    def __eq__(self, other):
        return self.key == other.key

    def __repr__(self):
        return f"({self.key}:#{self.orig_idx})"


def verify_stability(arr):
    for i in range(len(arr) - 1):
        if arr[i].key > arr[i + 1].key:
            return False, f"Sort failed at index {i}: {arr[i]} > {arr[i + 1]}"
        if arr[i].key == arr[i + 1].key and arr[i].orig_idx > arr[i + 1].orig_idx:
            return False, f"Stability broken at index {i}: {arr[i]} and {arr[i + 1]}"
    return True, "PASS"


def generate_patterns(n, seed=42):
    rng = random.Random(seed)
    patterns = {}

    # 1. All keys identical
    patterns["AllEqual"] = [StableItem(1, i) for i in range(n)]

    # 2. High duplicate density
    patterns["HighDups"] = [StableItem(rng.randint(0, 4), i) for i in range(n)]

    # 3. Medium duplicate density
    patterns["MediumDups"] = [StableItem(rng.randint(0, max(1, n // 5)), i) for i in range(n)]

    # 4. Shuffled duplicate pairs
    keys_pair = [i // 2 for i in range(n)]
    rng.shuffle(keys_pair)
    patterns["ShuffledPairs"] = [StableItem(k, i) for i, k in enumerate(keys_pair)]

    # 5. Reverse-sorted keys with duplicates
    keys_rev = sorted([rng.randint(0, max(1, n // 10)) for _ in range(n)], reverse=True)
    patterns["ReversedDups"] = [StableItem(k, i) for i, k in enumerate(keys_rev)]

    # 6. Sawtooth pattern with duplicates
    keys_saw = [(i % max(2, n // 10)) // 2 for i in range(n)]
    patterns["SawtoothDups"] = [StableItem(k, i) for i, k in enumerate(keys_saw)]

    return patterns


def run_stability_benchmark(target_sort, sizes=(10, 100, 1000), seed=43):
    print("--- Stability Benchmark ---")
    print(f"Target : {target_sort.__name__}")
    print(f"Sizes  : {sizes}, Seed={seed}\n")

    total_tests = 0
    passed_tests = 0

    for n in sizes:
        print(f"[N = {n}]")
        patterns = generate_patterns(n, seed=seed)
        for name, data in patterns.items():
            total_tests += 1
            arr = list(data)
            target_sort(arr)

            is_ok, msg = verify_stability(arr)
            if is_ok:
                passed_tests += 1
                print(f"  {name:<15} : PASS")
            else:
                print(f"  {name:<15} : FAIL -> {msg}")
        print()

    print(f"Summary: {passed_tests} / {total_tests} Passed")


if __name__ == "__main__":
    target_sort = None
    run_stability_benchmark(target_sort)
    pass
