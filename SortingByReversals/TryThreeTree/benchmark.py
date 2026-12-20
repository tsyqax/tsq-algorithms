import random
import time
from typing import Dict, List, Optional, Tuple
from TryThreeTree import reversal_sort


def exact_bfs_reversal_sort(
    arr: List[int],
) -> Tuple[int, List[Tuple[int, int]]]:
  """Bidirectional BFS ground-truth solver for small permutations (n <= 10)."""
  start = tuple(arr)
  target = tuple(sorted(arr))
  if start == target:
    return 0, []

  n = len(arr)
  front: Dict[Tuple[int, ...], List[Tuple[int, int]]] = {start: []}
  back: Dict[Tuple[int, ...], List[Tuple[int, int]]] = {target: []}

  while front and back:
    if len(front) <= len(back):
      nxt_front = {}
      for curr, path in front.items():
        for i in range(n):
          for j in range(i + 1, n):
            nxt = curr[:i] + curr[i : j + 1][::-1] + curr[j + 1 :]
            if nxt in back:
              full_path = path + [(i, j)] + back[nxt][::-1]
              return len(full_path), full_path
            if nxt not in front and nxt not in nxt_front:
              nxt_front[nxt] = path + [(i, j)]
      front = nxt_front
    else:
      nxt_back = {}
      for curr, path in back.items():
        for i in range(n):
          for j in range(i + 1, n):
            nxt = curr[:i] + curr[i : j + 1][::-1] + curr[j + 1 :]
            if nxt in front:
              full_path = front[nxt] + (path + [(i, j)])[::-1]
              return len(full_path), full_path
            if nxt not in back and nxt not in nxt_back:
              nxt_back[nxt] = path + [(i, j)]
      back = nxt_back

  return -1, []


def generate_scrambled(
    n: int = 30, scramble_moves: int = 15, seed: Optional[int] = None
) -> List[int]:
  """Generates a permutation scrambled by `scramble_moves` non-repeating reversals."""
  if seed is not None:
    random.seed(seed)
  arr = list(range(1, n + 1))
  last_move = None

  for _ in range(scramble_moves):
    while True:
      i = random.randint(0, n - 2)
      j = random.randint(i + 1, n - 1)
      if (i, j) != last_move:
        break
    arr[i : j + 1] = reversed(arr[i : j + 1])
    last_move = (i, j)

  return arr


def generate_structural_traps(n: int) -> Dict[str, List[int]]:
  """Constructs classic hard pathological instances (Strips, Gollan, Hurdles)."""
  traps: Dict[str, List[int]] = {}

  # Trap 1: Interleaved ascending strips
  blocks = [list(range(i, min(i + 2, n + 1))) for i in range(1, n + 1, 2)]
  traps["False_Strips_Interleaved"] = [
      x for b in (blocks[1::2] + blocks[::2]) for x in b
  ]

  # Trap 2: Interleaved descending strips
  rev_blocks = [b[::-1] for b in blocks]
  traps["Reversed_Strips_Interleaved"] = [
      x for b in (rev_blocks[1::2] + rev_blocks[::2]) for x in b
  ]

  # Trap 3: Gollan-like overlapping chain twist
  gollan = list(range(1, n + 1))
  for i in range(0, n - 2, 2):
    gollan[i : i + 3] = gollan[i : i + 3][::-1]
  traps["Gollan_Chain_Twist"] = gollan

  # Trap 4: Overlapping hurdles structure
  hurdle = list(range(1, n + 1))
  step = max(2, n // 5)
  for start in range(0, n - step * 2, step):
    end = min(n, start + step * 2)
    hurdle[start:end] = hurdle[start:end][::-1]
  traps["Overlapping_Hurdles"] = hurdle

  return traps


def run_exact_benchmark(n: int = 10, trials: int = 100, seed: int = 42) -> None:
  """Evaluates exact optimality match and approximation ratio against Bidirectional BFS."""
  random.seed(seed)
  base = list(range(1, n + 1))

  exact_matches = 0
  total_my_moves = 0
  total_opt_moves = 0
  total_ratio = 0.0
  max_ratio = 0.0
  counterexamples = []

  for _ in range(trials):
    arr = base[:]
    random.shuffle(arr)

    my_cnt, my_moves, res = reversal_sort(arr)
    assert res == base, f"Sort failed: {arr} -> {res}"

    opt_cnt, opt_moves = exact_bfs_reversal_sort(arr)
    ratio = (my_cnt / opt_cnt) if opt_cnt > 0 else 1.0
    total_ratio += ratio
    max_ratio = max(max_ratio, ratio)

    total_my_moves += my_cnt
    total_opt_moves += opt_cnt

    if my_cnt == opt_cnt:
      exact_matches += 1
    elif len(counterexamples) < 5:
      counterexamples.append((arr, my_cnt, my_moves, opt_cnt, opt_moves))

  print("=" * 52)
  print(f" Exact Approximation Benchmark (n={n}, trials={trials})")
  print("=" * 52)
  print(f" - Sort Accuracy   : 100.0% ({trials}/{trials})")
  print(
      f" - Optimal Match   : {exact_matches / trials * 100:5.1f}%"
      f" ({exact_matches}/{trials})"
  )
  print(f" - Avg Moves (Mine): {total_my_moves / trials:.2f}")
  print(f" - Avg Moves (Opt) : {total_opt_moves / trials:.2f}")
  print(f" - Avg Approx Ratio: {total_ratio / trials:.3f}x")
  print(f" - Max Approx Ratio: {max_ratio:.3f}x")
  print("=" * 52)

  if counterexamples:
    print("\n[Counterexamples (Top 5)]")
    for idx, (arr, my_cnt, my_moves, opt_cnt, opt_moves) in enumerate(
        counterexamples, 1
    ):
      print(f"\n #{idx} Input : {arr}")
      print(f"    Mine  : ({my_cnt} moves) {my_moves}")
      print(f"    Opt   : ({opt_cnt} moves) {opt_moves}")
    print("\n" + "=" * 52)


def run_large_benchmark(
    n: int = 40, scramble_moves: int = 50, trials: int = 50, seed: int = 42
) -> None:
  """Evaluates scalability and upper-bound compliance on larger permutations."""
  if seed is not None:
    random.seed(seed)

  base = list(range(1, n + 1))
  le_scramble_cnt = 0
  total_my_moves = 0
  max_my_moves = 0
  start_time = time.perf_counter()

  for _ in range(trials):
    arr = generate_scrambled(n=n, scramble_moves=scramble_moves)
    my_cnt, _, res = reversal_sort(arr)
    assert res == base, f"Sort failed: {arr} -> {res}"

    total_my_moves += my_cnt
    max_my_moves = max(max_my_moves, my_cnt)
    if my_cnt <= scramble_moves:
      le_scramble_cnt += 1

  elapsed = time.perf_counter() - start_time

  print("=" * 52)
  print(f" Large-Scale Scramble Benchmark (n={n}, trials={trials})")
  print(f" Scramble Upper Bound : {scramble_moves} moves")
  print("=" * 52)
  print(f" - Sort Accuracy      : 100.0% ({trials}/{trials})")
  print(
      f" - <= Scramble Moves  : {le_scramble_cnt / trials * 100:5.1f}%"
      f" ({le_scramble_cnt}/{trials})"
  )
  print(f" - Avg Moves (Mine)   : {total_my_moves / trials:.2f}")
  print(f" - Max Moves (Mine)   : {max_my_moves}")
  print(
      f" - Elapsed Time       : {elapsed:.3f}s"
      f" ({elapsed / trials * 1000:.2f}ms / trial)"
  )
  print("=" * 52)


def find_adversarial_worst_case(
    n: int = 30,
    target_opt_bound: int = 15,
    generations: int = 80,
    pop_size: int = 40,
) -> Tuple[List[int], int]:
  """Evolutionary black-box fuzzer searching for worst-case approximation inputs."""

  def apply_flips(flips: List[Tuple[int, int]]) -> List[int]:
    arr = list(range(1, n + 1))
    for i, j in flips:
      arr[i : j + 1] = arr[i : j + 1][::-1]
    return arr

  def random_flip() -> Tuple[int, int]:
    i, j = sorted(random.sample(range(n), 2))
    return (i, j)

  population = [
      [random_flip() for _ in range(target_opt_bound)] for _ in range(pop_size)
  ]
  best_arr: List[int] = []
  best_score = -1

  for _ in range(generations):
    scored_pop = []
    for flips in population:
      arr = apply_flips(flips)
      score, _, _ = reversal_sort(arr)
      scored_pop.append((score, flips, arr))

      if score > best_score:
        best_score = score
        best_arr = arr.copy()

    scored_pop.sort(key=lambda x: x[0], reverse=True)
    survivors = [x[1] for x in scored_pop[: pop_size // 4]]

    next_pop = survivors[:]
    while len(next_pop) < pop_size:
      parent = random.choice(survivors)
      child = parent[:]
      for _ in range(random.randint(1, 2)):
        idx = random.randrange(target_opt_bound)
        child[idx] = random_flip()
      next_pop.append(child)
    population = next_pop

  return best_arr, best_score


def run_stress_suite(n: int = 30, opt_bound: int = 15) -> None:
  """Runs pathological traps and evolutionary adversarial counterexample hunting."""
  print(f"\n=== Structural Trap Tests (N={n}) ===")
  for name, trap_arr in generate_structural_traps(n).items():
    moves, _, _ = reversal_sort(trap_arr)
    print(f" - {name:28s}: {moves} moves")

  print(
      f"\n=== Black-Box Adversarial Fuzzer (N={n}, Opt Bound <= {opt_bound}) ==="
  )
  worst_arr, worst_moves = find_adversarial_worst_case(
      n=n, target_opt_bound=opt_bound, generations=10, pop_size=20
  )
  print(f" - Guaranteed Opt Upper Bound : <= {opt_bound} moves")
  print(
      f" - Heuristic Moves            : {worst_moves} moves"
      f" (Worst Ratio >= {worst_moves / opt_bound:.2f}x)"
  )
  print(f" - Worst-Case Instance        : {worst_arr}")


if __name__ == "__main__":
  run_exact_benchmark(n=10, trials=100, seed=42)
  # run_large_benchmark(n=40, scramble_moves=50, trials=50, seed=42)
  # run_stress_suite(n=30, opt_bound=15)
