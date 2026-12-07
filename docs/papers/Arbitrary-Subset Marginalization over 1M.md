# Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning

*Source: Arbitrary-Subset Marginalization over 1M.pdf (7 pages)*

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
1
Arbitrary-Subset Marginalization over 1M-Entry Joint
Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
Romain Abdel-Aal · December 2026
Abstract
Real-world inference frequently requires conditioning a high-dimensional joint distribution on an
arbitrary, dynamically changing subset of observed variables S ⊆
,
, D
—such as asynchronous robotics sensors or heavily occluded graphical models—without rebuilding
the spatial index whenever the observation mask changes. We extend XPv4 with three primitives: (i)
sign-safe outward slack up
x
x
I x I
η
preventing 1-ULP bound under-estimation when Euclidean scores are negative; (ii) 32-byte dimension
padding (D_pad = (D+31)&~31) supporting arbitrary dimensions D
,
; and (iii) Active-Mask AABB-L2 pruning, which bounds max
t
B
d
S
Q d
K t , d
max

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
2
d
t,d
strictly over active coordinates using outward-rounded block intervals
L B
d
s B , U B
d
s B
B
B
,U B
B
. Across 1,048,576 joint states (-fsanitize=address,undefined clean): Asynchronous Multi-Sensor
Assimilation (D=24, xpv4_query_masked): Assimilating sequential GPS (3/24) -> GPS+IMU (9/24)
-> GPS+IMU+LiDAR (15/24) packets over the same frozen index cuts unobserved velocity RMSE by
279× (0.3906 -> 0.0023 -> 0.0014) as chunk opening drops from 12.798% (5.25 ms) to 1.523% (1.00
ms) and 0.778% (0.53 ms). Sparse Marginal Bayesian Inference (D=48, 87.5% Masked): Observing
only 6/48 variables matches an unpruned FP64 marginalized oracle to logZ_err = 1.76e-10 and
Z0_err = 1.36e-08 in 4.42 ms (19.293% chunks opened). High-Dimensional Masking Boundary
(D=256, 75% Masked): On 524,288 16×16 Gabor image patches with 64/256 visible pixels (7.72%
hidden-pixel relative error), pruning degrades to 47.165% open chunks (198.50 ms), delineating the
practical dimensionality envelope of Active-Mask AABB pruning.

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
3
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Sign-Safe Outward Slack & Active-Mask Marginalization
When a query observes only subset S ⊆
,
, D
, missing coordinates d ∉ S
S cannot be zeroed inside
Q
K t
t
without injecting spurious terms K t , d
K t,d
. Instead, because every block B B already stores outward-rounded int8_t intervals
L B

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
4
d
, U B
d
B
B
satisfying L B
d
s B
K t , d
U B
d
s B L B
B
t,d
B
B
, the exact masked squared distance satisfies: min
t
B
d
S
Q d
K t , d
d
S max
, L B
d

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
5
s B
Q d , Q d
U B
d
s B
: d S , min
Q , B
min
d
t,d
B
B
d
,Q d
B
B
S,min
Yielding the guaranteed upper bound
d S , min

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
6
Q , B
d S,min
strictly over S S with zero index reconstruction. Moreover, whenever inner-product or centroid bounds x x are
negative, multiplying x ⋅ η x⋅η
η
) erroneously shifts x x toward
(causing false pruning on negative tight bounds); replacing x ⋅ η x⋅η by up
x
x
I x I
η
ensures strict outward relaxation for all signs.
2. Empirical Results & Operational Boundaries (ASAN/UBSAN rc = 0)
Workload (N = 2^20, 524K at D=256) Observed Mask Chunks Opened CPU Latency Exactness / Physical
Metric KALMAN-PARTICLE (D=24) — GPS 3 / 24 12.798% 5.25 ms Vel_RMSE = 0.3906, Neff = 4938.3
KALMAN-PARTICLE (D=24) — GPS+IMU 9 / 24 1.523% 1.00 ms Vel_RMSE = 0.0023, Neff = 9.3
KALMAN-PARTICLE (D=24) — +LiDAR 15 / 24 0.778% 0.53 ms Vel_RMSE = 0.0014 (279× ↓), Neff =
2.0 ANYMASK-BAYESNET (D=48) 6 / 48 (87.5% hidden) 19.293% 4.42 ms logZ_err = 1.76e-10, Z0_err =
1.36e-08 vs FP64 INPAINT-256D (D=256, N=524K) 64 / 256 (75% hidden) 47.165% 198.50 ms
Hidden-pixel rel. err 7.72%, Neff = 4385.3 Interpretation & Scope: In ANYMASK-BAYESNET, the inferred
posterior mean (-0.433, -0.645, ...) shrinks toward the prior relative to the true hidden sample (-0.919, -0.928,
...) because 6/48 observations leave the latent causes genuinely underdetermined—yet XPv4 matches the exact
FP64 Bayesian posterior to 1.36e-08. In KALMAN-PARTICLE, assimilation represents instantaneous
state-manifold fusion (analogous to static particle likelihood reweighting [1]) rather than recursive temporal
prediction x t
f
x t
x
t
. In INPAINT-256D, KD-partitioning across all 256 coordinates loosens boxes when 75% of dimensions are
masked, marking D = 256 with heavy occlusion as the crossover boundary where pruning approaches brute
force.

Arbitrary-Subset Marginalization over 1M-Entry Joint Manifolds via Sign-Safe Active-Mask AABB-L2 Pruning
7
References
[1] A. Doucet, S. Godsill, and C. Andrieu, "On sequential Monte Carlo sampling methods for Bayesian filtering," Statistics
and Computing, vol. 10, no. 3, pp. 197–208, 2000.
