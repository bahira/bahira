# Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning

*Source: XENO-DP-ORACLE.pdf (9 pages)*

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
1
Privacy-Bounded Exponential Mechanism Sampling via
Adaptive-Cutoff BVH Pruning
Romain Abdel-Aal · December 2026
Abstract
The McSherry-Talwar Exponential Mechanism [1] achieves I I -differential privacy ( I I -DP) over
a discrete candidate set
K t
t
N
t
of utility u
D , t
Q , K t
t
(sensitivity ∆ u ∆u ) by sampling one item t ∗ t ∗
with probability ∝ exp
I
∆ u
Q , K t
I
t
. A common implementation mistake is to replace randomized sampling with the deterministic
Boltzmann expectation E β
V
E β
—which leaks single-record outliers with probability 1 ( I actual
I actual

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
2
)—or to prune with a fixed I I -independent cutoff (such as m best
m best
), which degrades tail privacy δ
N e I
at large I I . We formulate a corrected Randomized Exponential Mechanism Sampler inside XPv4's
O
O
engine using two-level chunk-prefix categorical sampling over surviving weights, paired with a
privacy-scaled pruning cutoff ∆ cut
I , δ
I
ln
N
δ
∆ cut
I
. Independently verified in C/OpenMP at N
(26–139 ms, 0 errors), our implementation both exposes and proves a fundamental privacy-pruning
theorem: for realistic privacy budgets ( I
) over bounded utilities, indistinguishability forces 100% of chunks to remain open, whereas BVH
pruning accelerates only high- I I or wide-utility-range regimes once ∆ cut
I , δ
∆ cut
is properly calibrated.

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
3
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Two Differential Privacy Bugs Corrected
Deterministic Expectation Leakage: Returning the deterministic expectation E β
Income
E β
[Income] across neighboring datasets D
, D
D
,D
differing in one extreme outlier (80.77 vs. 81.04 at I
I
) violates differential privacy completely: observing exact floating-point output distinguishes D
D
from D
D

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
4
deterministically ( I actual
I actual
), even if I ln
Z
D
ln
Z
D
I
I
holds for the partition constant. True I I -DP requires randomized sampling of t ∗ t ∗
from the Boltzmann weights [1] (or adding calibrated Laplace/Gaussian noise directly to E
V
using global sensitivity). Fixed-Cutoff Tail Violation at High I I : Pruning blocks below m best
∆ cut m best
cut
sets their sampling probability to 0, relaxing
I ,
I , δ
-DP. If a single record shift between D
D
and D
D
raises one candidate's log-weight by at most I
I

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
5
, any pruned record has probability
e I
∆ cut
cut
on the neighboring dataset. With fixed ∆ cut
∆ cut
at N
and I
, the union-bound tail δ
N e I
e
e
is unacceptably large. Guaranteeing δ I
N
requires scaling the cutoff adaptively: ∆ cut
I , δ
I
ln
N δ
∆ cut
I
δ N
2. Exact

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
6
O
O
Chunk-Categorical Sampler & Empirical Verification ( N
Inside XPv4 O
O
: Find peak m best
max
t β
Q , K t
m best
t
t
β
I
∆ u
I
In parallel, compute exact chunk partition sums W c
t
c exp
β
Q , K t
m best
W c
t
best

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
7
for all chunks with UB
c
m best
∆ cut
best
cut
. Draw u
∼ Uniform
,
c W c
u
∼Uniform(0,∑ c
W c
to select chunk c ∗ c ∗
proportional to W c W c
, and draw u
∼ Uniform
, W c ∗
u
∼Uniform(0,W c ∗
to sample exact record t ∗
c ∗ t ∗
∗
—producing an exact categorical draw within total variation distance
N e
∆ cut
cut
of the true Exponential Mechanism. Live C/OpenMP Verification (1,048,576 unit vectors in 16D, ∆ u

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
8
, fixed ∆ cut
∆ cut
Privacy Budget I I Latency (1M records) Chunks Opened (O2_ch) Sampled Output t ∗ t ∗
Tail Bound N e I
Ne
0.5 26.46 ms 100.00% 920,673 (random) 9.31 × 10^-7 2.0 25.98 ms 100.00% 843,431 (random) 1.97 × 10^-6
8.0 139.46 ms 100.00% 19,599 (random) 3.96 × 10^-5 24.0 58.82 ms 100.00% 395,570 (random) 1.18 ×
10^-1 (requires larger ∆ cut ∆ cut
Privacy-Pruning Impossibility at Small I I : When I
and utility is bounded (
Q , K t
,
t
, ∆ u
), the total score span m best
m min
β
∆ cut m best
min
cut
. Every record retains non-negligible Boltzmann mass, proving why exact
I , δ
-DP Exponential Mechanism sampling over dense records must evaluate 100% of chunks at strong privacy
guarantees—and why BVH pruning only applies when score ranges greatly exceed ∆ cut

Privacy-Bounded Exponential Mechanism Sampling via Adaptive-Cutoff BVH Pruning
9
I , δ
∆ cut
.
References
[1] F. McSherry and K. Talwar, "Mechanism Design via Differential Privacy," 48th Annual IEEE Symposium on Foundations
of Computer Science (FOCS), pp. 94–103, 2007.
