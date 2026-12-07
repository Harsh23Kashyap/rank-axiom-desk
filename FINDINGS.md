# Rank Axiom Desk

The necessity direction of RankSHAP Theorem 3.1, as written in the acquired ICLR
2025 paper, has a counterexample on nonnegative relevance labels.

Let D(r)=sum_j r_j/2^(j-1) and Q(r)=D(r)^2. Increasing a label cannot lower D.
A beneficial position swap changes D by (r_low-r_high)(w_high-w_low)>=0.
Since D is nonnegative and squaring is increasing there, Q satisfies both
relevance sensitivity and position sensitivity. It is smooth on the domain.

For two positions, Q(0,0)=0, Q(1,0)=1, Q(0,1)=1/4 and Q(1,1)=9/4.
The rectangular mixed difference is 1. Any additive sum f(r1)+g(r2) has
rectangular mixed difference zero. Therefore Q cannot have that additive form,
and cannot have the theorem's narrower shared-gain/discount form either.
The missing step is the inference from monotonicity to vanishing mixed partials.

The prospective finite census generated 80 relevance vectors and 414 eligible
single-label increases or favorable swaps. Both D and Q had zero violations
of those monotonicity checks. The additive control's mixed difference is zero.
The independently written Decimal/permutation checker reconstructed every saved
comparison, all 32 coalition values in two small games, and all 24 feature
permutations per game. It rejected planted arithmetic and missing-case corruption.

Secondary check: with ranking order fixed, labels [1,0] yield NDCG=1. Increasing
the second label to 2 gives approximately 0.8597186998521972 with linear gains
and the paper's logarithmic discounts, because the ideal denominator changes.
Using rational discounts (1,1/2), the corresponding exact ratio is 4/5.
This concerns comparisons across changing label sets. A fixed set of labels
across coalition evaluations does not have this normalization issue.

These results do not refute sufficiency of the additive gain-discount form or
the standard exact Shapley characterization for a fixed scalar coalition game.
They do not test the paper's empirical fidelity tables. No claim is made about
KernelSHAP approximation accuracy, natural retrieval performance, user benefits,
novelty, or external peer review. The finite census supports implementation
reproducibility; the analytic argument establishes the broader counterexample.

All cases are authored mathematical fixtures, not an acquired retrieval dataset.
No model, participant, GPU or paid API was used. No confidence interval applies
to this exhaustive finite census. The paper and candidate witness were inspected
before protocol registration; no blind discovery is claimed.
