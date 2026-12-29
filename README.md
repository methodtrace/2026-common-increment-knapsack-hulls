# How large must a common first increment be to make two knapsack hulls realizable? (computational artifact)

Exact programs for the paper "How large must a common first increment be to make two knapsack hulls realizable?" by Prashant Chaudhary and Kapil Khandelwal.

## Identifiers

- This version (1.0.0): https://doi.org/10.5281/zenodo.25472018
- All versions: https://doi.org/10.5281/zenodo.25472017
- Preprint: https://arxiv.org/abs/2612.44057 (https://doi.org/10.48550/arXiv.2612.44057)
- Published version: none yet
- Repository: https://github.com/methodtrace/2026-common-increment-knapsack-hulls, tag v1.0.0

## Checks

Run this from the top folder of the repository with Python 3.9 or later. Only the standard library is needed.

    python3 -B run_all.py

The driver checks every file against `MANIFEST.sha256`, copies the scripts to a temporary directory, runs five jobs in parallel and compares each output with its file in `expected`. It takes under a minute. The last line it prints is `all results match MANIFEST.sha256 byte for byte`. All tests use integer or rational arithmetic.

No proof in the paper uses a computation. These runs test the constructions and some of the statements on finitely many inputs.

| Result | File in scripts | Coverage |
|---|---|---|
| Lemma 5.1, Theorems 5.2 and 5.5 | check_instances.py | Both hulls rebuilt from the items for 4594 instances, at the bound and above it. |
| Hypotheses of Lemma 5.1, cost in Lemma 5.6 | check_conditions.py | 2400 dominant pairs of lengths up to 32. |
| Theorem 3.3, construction and opening example; Proposition 3.4 | check_exact.py | 486 instances at the threshold and above it; this construction fails just below it. The opening example rebuilt at X = 121, 122, 123, 124. The instance for X = 3 in Proposition 3.4. |
| Lemma 3.2 | check_counting.py | Every choice of witnesses in 146 instances that realize a two-level pair. The pair bound (5) is tested on only 6 pairs outside B, and no terminal witness without a long item occurs. |
| Lemmas 2.2 and 5.3, constant in Section 6 | check_lemmas.py | 2000 changes of item values, all windows for k up to 120, one long pair. |

Theorem 4.1 concerns every instance that realizes a pair, so no finite run can test it. The same holds for the lower bound in Theorem 3.3 and for the gap in Proposition 3.4.

## Building an instance

    python3 -B scripts/construct.py --h 20 17 15 10 8 5 4 2 --rho 11 10 8 8 7 4 3

This builds an instance for the given pair, rebuilds both hulls and prints the items. It uses the cheaper of the two constructions. Add `--x` to choose a larger common increment. A smaller value than the one reported can still be admissible.

## License

The code is licensed under the Apache License 2.0 (`LICENSE`, `NOTICE`). The reference results in `expected` are licensed under CC BY 4.0 (`LICENSE-DATA`).
