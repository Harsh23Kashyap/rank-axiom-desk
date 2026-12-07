# Ranking axioms: exact arithmetic audit

Registered 7 December 2026 before executing the audit. Paper text has already
been inspected, so the candidate counterexample is analytically motivated,
not a blind discovery. No held-out generalization or statistical power claim.

Question: do relevance sensitivity and position sensitivity force the additive,
separable metric form asserted in RankSHAP Theorem 3.1 / Appendix A?

Baseline: linear-gain discounted cumulative gain D(r)=sum r[j]/2**j,
zero-indexed ranks. These rational discounts satisfy the theorem's discount
conditions. Extension: Q(r)=D(r)**2 on nonnegative relevance vectors.
Both functions are smooth on the domain and monotone in each relevance label.
For a favorable swap, D cannot decrease; squaring preserves that order on the
nonnegative domain. Q is generally not additively separable.

Primary endpoint: produce an exact nonzero rectangular mixed difference
Q(1,1)-Q(1,0)-Q(0,1)+Q(0,0), alongside zero for D. Every additive
sum of one-variable functions must have rectangular mixed difference zero.
Success means a positive rational witness and zero axiom violations on the
registered finite census. The analytic proof, not finite testing, extends
the conclusion to all nonnegative labels.

Census: list lengths 2 and 3, relevance labels {0,1,2,3}; every vector,
every single-label increase remaining in that set, every beneficial pair swap.
No seeds, trained models, external dataset, participants, or confidence interval.
Stop after complete enumeration. No tuning, replacement, or extra cases selected
to alter the endpoint. Keep every vector and comparison in raw JSON.

Secondary registered checks:
- NDCG with a recomputed ideal denominator: label change (1,0) to (1,2),
  fixed ranking, rational discounts and the paper's logarithmic discounts.
  Report a relevance-sensitivity failure only for this changing-label domain.
  With labels fixed across coalitions, this objection does not apply.
- Exact Shapley coalition attribution of a small authored ranking game under
  D and Q, using all subsets. Check efficiency and a dummy feature, independently
  compare with all feature permutations. No KernelSHAP approximation is claimed.

Independent checker: implement formulas separately, consume saved raw results,
validate denominators and every comparison, and reject at least one planted
arithmetic corruption. Repeat the bounded run and compare deterministic results.

Interpretation: a counterexample limits the necessity direction of the theorem
as written. It does not invalidate the sufficiency direction, the standard
Shapley characterization for a fixed scalar game, or the reported benchmark
outcomes. A finite pass alone cannot prove a universal theorem. No novelty or
external review is claimed. Search for corrections before outreach.
