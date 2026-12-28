## Heresy Median Pivot
Select pivot well!  
Below description by AI, because my energy is almost zero.

### Family
- hmp-plus (Non-Deterministic / Security Purpose):
  - Uses a k-bit cryptographic OS seed (os.urandom) to prevent white-box adversarial prediction, yielding a theoretical collapse probability of 1 / 2^k.
  - Steps:
    1. Entropy Mixing: Fold the seed with subarray dimensions (n, depth, q1, q3, low, high) via Add-XOR operations to produce a state hash h.
    2. Stratified 5-Point Sampling: Select 2 indices from the left half (a1, a2), 2 indices from the right half (a3, a4 with a1 chained), and the center (mid).
    3. 6-Comparison Median: Resolve the exact median of the 5 elements using a 6-comparison sorting network.

- hmpX (Deterministic Tier):
  - Uses deterministic runtime execution states (depth, total_comp, total_swap) to dynamically shift sample coordinates without external RNG overhead.
  - hmp3 (3-Sample):
    1. Pick the center (mid), one left-half offset based on q1 + total_comp, and one right-half offset based on q3 + total_swap + depth.
    2. Return the median of the 3 values (3-4 comparisons).
  - hmp5 (5-Sample):
    1. Combine two fixed anchors (low, mid), one full-range depth-shifted index (high + n - depth), one left-half offset (q1 + depth), and one right-half offset (q3 + depth + low).
    2. Compute the median via a 6-comparison network.
  - hmp7 (7-Sample):
    1. Combine three fixed anchors (low, mid, high), two state-warped half offsets (q1 + total_comp on left, q3 + total_swap on right), and two full-range offsets (mid + n - depth, mid + right_size + 2).
    2. Compute the median via a 7-element partial sorting network (10-11 comparisons).
  - hmp15 (15-Sample / Median-of-3-Groups-of-5):
    1. Extract three independent 5-element medians: Group 1 (Fixed Mo5 evenly spaced), Group 2 (hmp5 depth-warped sampling), and Group 3 (mid, high, plus total_comp / depth / total_swap warped offsets).
    2. Return the median of the three resulting group medians (20-22 comparisons total).


### Bench
```
=== Pivot Head-to-Head Matchup (N=1000, Runs=30, Depth=3, seed=64) ===

>>> Pattern: Random <<<
Match / Logic      | Time(us) | PivCmp |  Swaps | AvgBal | WstBal
------------------------------------------------------------------
-- [Match 1] --
  Std_Random (1)   |     7.40 |    0.0 |  159.0 |  0.237 |  0.010
  hmp_plus   (5)   |     7.16 |    6.0 |  211.0 |  0.338 |  0.107
-- [Match 2] --
  Fixed_Mo3  (3)   |     2.00 |    3.5 |  188.3 |  0.288 |  0.024
  hmp3       (3)   |     2.52 |    3.4 |  196.8 |  0.313 |  0.065
-- [Match 3] --
  Fixed_Mo5  (5)   |     3.02 |    6.0 |  211.1 |  0.333 |  0.185
  hmp5       (5)   |     3.19 |    6.0 |  215.7 |  0.355 |  0.148
-- [Match 4] --
  Ninther    (9)   |     4.90 |   13.3 |  212.3 |  0.349 |  0.088
  hmp7       (7)   |     4.47 |   10.7 |  221.7 |  0.354 |  0.174
  hmp15     (15)   |     7.65 |   21.3 |  221.4 |  0.368 |  0.186

>>> Pattern: OrganPipe <<<
Match / Logic      | Time(us) | PivCmp |  Swaps | AvgBal | WstBal
------------------------------------------------------------------
-- [Match 1] --
  Std_Random (1)   |     6.18 |    0.0 |  310.0 |  0.310 |  0.310
  hmp_plus   (5)   |     4.83 |    6.0 |  225.9 |  0.292 |  0.036
-- [Match 2] --
  Fixed_Mo3  (3)   |     2.29 |    4.0 |    1.0 |  0.001 |  0.001
  hmp3       (3)   |     2.07 |    3.2 |  214.8 |  0.243 |  0.002
-- [Match 3] --
  Fixed_Mo5  (5)   |     2.47 |    6.0 |  251.0 |  0.499 |  0.499
  hmp5       (5)   |     2.89 |    6.0 |  248.0 |  0.495 |  0.495
-- [Match 4] --
  Ninther    (9)   |     4.52 |   12.0 |  126.0 |  0.251 |  0.251
  hmp7       (7)   |     4.65 |   11.0 |  183.7 |  0.268 |  0.007
  hmp15     (15)   |     7.14 |   20.4 |  248.6 |  0.496 |  0.495

>>> Pattern: Sawtooth <<<
Match / Logic      | Time(us) | PivCmp |  Swaps | AvgBal | WstBal
------------------------------------------------------------------
-- [Match 1] --
  Std_Random (1)   |     5.94 |    0.0 |  230.0 |  0.455 |  0.455
  hmp_plus   (5)   |     4.72 |    6.0 |  171.8 |  0.273 |  0.029
-- [Match 2] --
  Fixed_Mo3  (3)   |     1.83 |    4.0 |    9.0 |  0.009 |  0.009
  hmp3       (3)   |     2.01 |    2.9 |  161.0 |  0.246 |  0.009
-- [Match 3] --
  Fixed_Mo5  (5)   |     2.79 |    6.0 |  250.0 |  0.495 |  0.495
  hmp5       (5)   |     2.90 |    6.0 |  240.0 |  0.475 |  0.475
-- [Match 4] --
  Ninther    (9)   |     4.47 |   12.0 |  182.0 |  0.257 |  0.257
  hmp7       (7)   |     4.97 |   10.1 |  167.7 |  0.270 |  0.029
  hmp15     (15)   |    15.55 |   22.0 |  250.0 |  0.495 |  0.495

>>> Pattern: ManyDups <<<
Match / Logic      | Time(us) | PivCmp |  Swaps | AvgBal | WstBal
------------------------------------------------------------------
-- [Match 1] --
  Std_Random (1)   |    13.24 |    0.0 |  248.0 |  0.332 |  0.154
  hmp_plus   (5)   |    12.21 |    6.0 |  268.1 |  0.378 |  0.157
-- [Match 2] --
  Fixed_Mo3  (3)   |     3.90 |    3.2 |  261.1 |  0.363 |  0.154
  hmp3       (3)   |     5.00 |    3.2 |  242.7 |  0.324 |  0.147
-- [Match 3] --
  Fixed_Mo5  (5)   |     6.05 |    6.0 |  262.5 |  0.355 |  0.163
  hmp5       (5)   |     6.60 |    6.0 |  265.4 |  0.373 |  0.161
-- [Match 4] --
  Ninther    (9)   |    10.57 |   13.4 |  268.6 |  0.370 |  0.163
  hmp7       (7)   |    10.45 |   10.9 |  274.7 |  0.383 |  0.188
  hmp15     (15)   |    16.12 |   20.9 |  278.1 |  0.402 |  0.175

```
