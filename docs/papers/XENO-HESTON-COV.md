# Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths

*Source: XENO-HESTON-COV.pdf (7 pages)*

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
1
Kernel-Smoothed Path-Dependent Heston Option
Pricing and Single-Pass Covariance Greeks over 1M
Simulated Paths
Romain Abdel-Aal · December 2026
Abstract
Pricing path-dependent exotic derivatives (Asian and barrier options) and computing their hedging
sensitivities ( ∆ ∆ ) under Heston's stochastic volatility model [1] typically requires simulating
hundreds of thousands of fresh Monte Carlo trajectories per quote—and re-simulating or applying
likelihood-ratio / pathwise differentiation [2] for Greeks. We present XENO-HESTON-COV,
pre-simulating N
Heston Euler-Milstein paths indexed by initial/regime parameters
S
, v
, ρ
,v
alongside discounted Asian, Up-and-Out barrier ( B
), and vanilla payoffs V t
R
V t
. Querying a live market state
S
, v
, ρ

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
2
O
O
γ
, UB ball,L2 UB ball,L2
) evaluates all three exotic prices simultaneously in 3.02 ms—yielding Asian Call $7.408 ( ∆
), Up-and-Out Barrier Call $3.968 ( ∆
, capturing the authentic negative barrier-knockout sensitivity), and Vanilla Call $11.532. Crucially,
we prove and verify to 3.02e-13 precision that kernel-smoothed Delta follows in the same single pass
via the covariance identity ∆
S
E β
V
β Cov
β
K S
, V
E β
β
S
, avoiding both finite-difference re-querying and Malliavin weight storage.

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
3
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Formulation: Single-Pass Kernel Covariance Greeks
Given a library of N
pre-simulated Heston paths [1] indexed by parameter keys K t
S
, t , v
, t , ρ t
K t
,v
,ρ t
and payoff vectors V t
R
V t
, an O
O
γ
) query at target state Q
S
∗ , v

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
4
∗ , ρ ∗
∗
,v
∗
,ρ ∗
evaluates the kernel-smoothed conditional expectation: P
Q
E β
V
t exp
β
Q
K t
V t
t exp
β
Q
K t
P
β
t
β
t
t

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
5
β
t
t
Differentiating directly with respect to Q
S
∗ Q
∗
(analogous to score-function / likelihood-ratio differentiation [2], without requiring Malliavin stochastic
weights) gives the exact sensitivity of the kernel estimator in the same single pass: ∆ kernel
P
Q
S
∗
β
t p t
K t ,
E β
K
V t
P
Q
β Cov
β
K S
, V

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
6
∆ kernel
∗
P
t
p t
β
t
P
β
S
2. Empirical Results & Limitations (
N
Heston Paths) Exotic Pricing & Greeks (3.02 ms / quote, ASAN/UBSAN rc = 0): At
S
, v
, ρ
, XPv4 prices Asian ($7.408, ∆
), Up-and-Out Barrier B
= 125 B=125 (3.968,)

Kernel-Smoothed Path-Dependent Heston Option Pricing and Single-Pass Covariance Greeks over 1M Simulated Paths
7
∆
), and Vanilla ($11.532) simultaneously. Single-Pass Covariance Identity Check: Independently verified in
NumPy against centered finite differences ( I
): FD = 0.56693733 vs beta * Cov = 0.56693733 (diff = 3.02e-13). Contract Scope: Indexing scalar payoffs V
t V t
fixes strike K K , barrier B B , maturity T T , and Heston dynamics
κ , θ , ξ
at build time; varying strikes or barriers dynamically requires indexing path summaries or payoff basis
functions.
References
[1] S. L. Heston, "A Closed-Form Solution for Options with Stochastic Volatility with Applications to Bond and Currency
Options," The Review of Financial Studies, vol. 6, no. 2, pp. 327–343, 1993. [2] M. Broadie and P. Glasserman,
"Estimating Security Price Derivatives Using Simulation," Management Science, vol. 42, no. 2, pp. 269–285, 1996.
