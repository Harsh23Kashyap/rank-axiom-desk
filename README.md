# Rank Axiom Desk

An independent mathematical audit of a ranking-metric characterization in
[RankSHAP](https://maroo.cs.umass.edu/pub/web/getpdf.php?id=1541), by Tanya Chowdhury,
Yair Zick and James Allan (ICLR 2025). The application compares an additive
discount sum with its square and exports exact four-point interaction witnesses.

The squared metric preserves both stated monotonicity axioms on nonnegative
labels but is not additively separable. The saved census contains 80 authored
vectors and 414 comparisons with no monotonicity violation for either metric.
This is a bounded theorem audit, not a reproduction of the retrieval benchmark.
See FINDINGS.md for the argument and its limits.

## Reproduce

Python 3.10+; standard library only, no package installation required.

```sh
python3 run.py
python3 check.py
python3 -m http.server 62517 --bind 127.0.0.1 --directory website
```

Open http://127.0.0.1:62517/ . The committed website contains the saved run.
After a new run, copy results/audit.json and results/independent-check.json to
website/ if intentionally updating the replay. Preserve the old run first.
The checker uses a separate Decimal implementation and feature permutations.
The raw output hash identifies all bytes in results/audit.json. Browser exports
are new receipt files, so their whole-file hashes will differ.

## Application

- Inspect the registered witness or enter another nonnegative integer rectangle.
- Compare with the additive control using exact rational arithmetic.
- Browse all 414 saved label increases and favorable swaps by case ID.
- Export a witness or saved comparison with source URL and full-audit SHA-256.
- Read the proof, normalization distinction, controls and limitations.

Browser calculations and saved-result replay are labelled separately. No inference
is performed. No claim of collaboration or endorsement by the authors is made.

## Source and rights

The original paper is linked, not redistributed. No upstream implementation was
copied. All application code and synthetic fixtures here were independently
created for this project. The competing MariaHeuss/RankingShap repository is a
different method and was not used. This repository has no dependency on its code.

## Verification state

Numerical checker passes. Browser, accessibility, deployment and artifact proofs
are recorded separately in QUALITY.md as they are performed; this README is
not evidence of a completed hosted audit. No email has been sent.
