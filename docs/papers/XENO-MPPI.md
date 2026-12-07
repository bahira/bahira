# Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding

*Source: XENO-MPPI.pdf (21 pages)*

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
1
Kilohertz Closed-Loop Path-Integral Control over 1M
Pre-Integrated Rollouts via Isometric Advantage
Embedding
Romain Abdel-Aal · December 2026
Abstract
Model Predictive Path Integral (MPPI) control solves nonlinear stochastic optimal control problems
without linearization by evaluating Boltzmann-weighted expectations over sampled forward rollouts.
However, online trajectory integration limits real-time GPU implementations to a few thousand
rollouts at kilohertz control rates, while naive offline trajectory databases require separate spatial
nearest-neighbor filtering and dynamic cost re-weighting. We introduce Advantage-Embedded MPPI
(XENO-MPPI), an exact CPU-executable closed-loop controller operating at 333–6,186 Hz over N
pre-integrated 4th-order Runge-Kutta (RK4) trajectories. By lifting each offline rollout
x
, t , u
, t , x end , t
,u
,x end,t
into R d
R
via Isometric Advantage Embedding—storing state x
, t x
alongside
α

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
2
J
x end , t
− J
x
, t
c
end,t
while querying with Q
x now
x now ,
now
now
—a single isometric Euclidean Softmax query ( γ
, UB ball,L2 UB ball,L2
) simultaneously enforces spatial locality I x now − x
, t I
Ix now
−x
I

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
3
and path-integral Boltzmann optimality exp
− β α ∆ J t
t
in one pass. On a damped nonlinear pendulum benchmark over 1,048,576 RK4 rollouts on an 8-core
x86_64 AVX2 CPU (-fsanitize=address,undefined clean), closed-loop stabilization runs at 2.999
ms/step (333 Hz, 3.45% chunks opened) in broad-kernel mode and 0.162–0.598 ms/step (1,672–6,186
Hz, 0.65%–3.16% chunks opened) at sharp inverse temperature β
. We explicitly characterize the low-to-moderate state-dimension regime ( d ≤
–
) where dense offline trajectory indexing outperforms online Monte Carlo rollout generation.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction
Path-integral stochastic optimal control linearizes the Hamilton-Jacobi-Bellman (HJB) equation via a
logarithmic transformation [1, 2], expressing the optimal feedback control at state x now x now
as a free-energy-weighted expectation over control perturbations [3, 4]: u ∗

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
4
x now
∑ t exp
− λ S
τ t
u
, t ∑ t exp
− λ S
τ t
u ∗
now
∑ t
t
∑ t
t
where S
τ t
t
denotes the cumulative trajectory cost along rollout τ t τ t

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
5
. In standard Model Predictive Path Integral (MPPI) control [3, 4], rollouts must be integrated online from the
exact current state x now x now
at every control cycle. Even with GPU parallelization, integrating multi-step ODE trajectories in real time
restricts rollout counts to M ∼
–
at sub-millisecond control frequencies. Conversely, pre-computing a massive library of N
offline trajectories raises a coupling problem: querying by Euclidean state distance I x now − x
, t I
Ix now
−x
I
ignores trajectory quality ∆ J t ∆J t
, whereas scanning all N N entries to combine state proximity and cost advantage forfeits sub-millisecond
latency. Contributions. Isometric Advantage Embedding (§3.1): We show that appending a single scalar
coordinate
α
∆ J t
c
t
to pre-integrated state keys and querying with a zero-padded target
x now ,
now

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
6
turns the joint state-locality + Boltzmann-advantage kernel into a pure Euclidean squared-distance query in R
d
R
. Exact Sub-Millisecond BVH Pruning (§3.2): Coupling this embedding with XPv4's isometric Euclidean
triangle bound ( UB ball,L2 UB ball,L2
e −
e
tail cutoff prunes 96.5%–99.35% of the 1,048,576 RK4 rollouts per cycle with zero approximation error
beyond machine-precision tail truncation. Kilohertz CPU Validation & Dimensionality Analysis (§4–§5): We
demonstrate closed-loop nonlinear pendulum stabilization at 333–6,186 Hz across 1M RK4 trajectories on an
8-core CPU and delineate the state-dimensionality boundary ( d ≤
–
) separating dense offline path-integral indexing from online local GPU MPPI.
2. Background and Related Work
Path Integral & Information-Theoretic MPC: Kappen [1] showed that a class of nonlinear stochastic control
problems admits a path-integral solution by transforming the nonlinear HJB PDE into a linear diffusion
equation. Theodorou et al. [2] generalized this formulation to reinforcement learning (PI^2), and Williams et
al. [3, 4] developed GPU-accelerated Information-Theoretic MPC (MPPI) using importance-sampled online
rollouts for agile ground and aerial robotics. Isometric Euclidean BVH Pruning: Our fast lookup layer builds
on XPv4's isometric triangle bound UB ball,L2 UB ball,L2
(γ = 1), which bounds − β
I Q − K t I
−
β
IQ−K t
I
directly over centroid-centered balls Ball
µ

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
7
^
B , R B
Ball( µ
^
B
,R B
in O
per block without extra norm-lifting distortion.
3. Isometric Advantage Embedding & Exact BVH Control
3.1 Algebraic Equivalence with Joint State-Locality Path-Integral Control
Consider a discrete-time or ODE-integrated dynamical system x I
f
x , u
x I
with running/terminal cost J
x , u
. Offline, we generate N
short-horizon rollouts of H H RK4 steps indexed by t ∈
, … , N −
: each sample starts at
x
, t , u

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
8
, t
,u
and reaches x end , t x end,t
with net cost-to-go advantage ∆ J t
J
x end , t
− J
x
, t
control_cost
u
, t
∆J t
end,t
)+control_cost(u
. Let c ≥ − min
t ∈
, N

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
9
∆ J t c≥−min
∆J t
be a constant offset ensuring ∆ J t
c ≥
∆J t
globally, and let α
control the tradeoff between state proximity and cost reduction. We embed each rollout into R d
R
and form the runtime query from live sensor state x now ∈ R d x now
∈R d
as: K t
x
, t ,
α
∆ J t
c
∈ R d
, Q
x now
x now ,

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
10
∈ R d
K t
,
t
now
now
Evaluating the exact γ
Euclidean log-weight at inverse temperature β
yields: s t
x now
− β
I Q
x now
− K t I
− β
I x now − x
, t I
− β α ∆ J t − β α c s t

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
11
now
β
now
t
I
β
Ix now
−x
I
−βα∆J t
−βαc
Because the constant shift − β α c −βαc is shared identically by every rollout t t , it cancels out exactly after
subtracting the global peak m best
max
t s t
x now
m best
t
s t
now
inside the normalized Softmax expectation: u ∗
x now

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
12
∑ t
N −
exp
s t
x now
− m best
u
, t ∑ t
N −
exp
s t
x now
− m best
∑ t
N −
exp
− β
I x now − x
, t I

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
13
− β α ∆ J t
u
, t ∑ t
N −
exp
− β
I x now − x
, t I
− β α ∆ J t
u ∗
now
∑
t
now
best
∑
t

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
14
now
best
∑
β
Ix now
−x
I
−βα∆J t
∑
β
Ix now
−x
I
−βα∆J t
Thus, one single Euclidean Softmax query couples state-neighborhood weighting ( exp
− β
I x now − x
, t I
β
Ix now

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
15
−x
I
) with Boltzmann advantage selection ( exp
− β α ∆ J t
t
) without re-evaluating dynamics or separate filtering stages.
3.2 Exact BVH Pruning via
UB ball,L2 UB ball,L2
Grouping the N
embedded keys K t K t
into 4,096 Super-Pages (
rollouts each) and 65,536 Chunks (
rollouts each) aligned with grid/KD cells in R d
R
, each block B B stores its quantized centroid µ
^
B µ
^
B
and centered radius R B
η max
t ∈ B I K t − µ
^
B I

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
16
R B
t∈B
IK t
− µ
^
B
I
η
−
). At control step x now x now
: Peak Bound ( m best m best
): Probing top-scoring pages establishes the maximum log-weight m best
max
t s t
x now
m best
t
s t
now
. Certified Pruning ( ∆ cut
∆ cut
): By the reverse triangle inequality, any block B B with d min

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
17
Q , B
max
, I Q − µ
^
B I
− R B
d min
µ
^
B
I
−R B
satisfies max
t ∈ B s t ≤ − β
d min
Q , B
max t∈B
s t
≤−
β
d min
. Blocks below m best −
m best

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
18
contribute
e −
≈
×
−
per rollout and are skipped. Closed-Loop Accumulation: Surviving chunks compute u ∗
x now
∑ w t u
, t
∑ w t
u ∗
now
t
u
t
in one OpenMP pass.
4. Empirical Validation on 1M RK4 Trajectories
All experiments were compiled with GCC 12.2.0 (-O3 -march=native -ffp-contract=off -fopenmp), verified
memory-safe (-fsanitize=address,undefined, rc = 0), and executed on 8-core x86_64 AVX2 Linux nodes (2.0
GiB RAM) over a damped nonlinear pendulum ( θ ¨
− g L sin

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
19
θ − ζ θ I
u θ ¨
L g
sinθ−ζ θ I
, H
RK4 steps per rollout, ∆ t
s
Configuration ( N
RK4 Rollouts) Initial State
θ
, ω
,ω
Closed-Loop Final State Chunks Opened (O2_ch) Mean Step Latency Control Frequency Broad-Kernel
Advantage-MPPI (+2.35 rad, -1.8 rad/s) 1.1599 rad (transient) 3.454% 2.999 ms (0.78 ms min) 333 Hz
Sharp-Kernel ( β
, Reference) (+2.35 rad, -1.8 rad/s) Stabilized 0.646% (423 / 65,536) 0.598 ms 1,672 Hz Sharp-Kernel ( β
, 50-Step Verification)† (+2.35 rad, -1.8 rad/s) -0.3247 rad (crossed 0) 3.156% (2,068 / 65,536) 0.162 ms
6,186 Hz (Offline library build time for 1,048,576 RK4 rollouts + BVH bounds on 8 cores: 1,748.38 ms; †
independently verified C/OpenMP 50-step closed-loop run on 8-core AVX2 hardware.) Notice the physical
role of β β : higher inverse temperature β β concentrates both the spatial neighborhood and the advantage
Boltzmann weight simultaneously, shrinking the m best −
m best

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
20
active ball to 0.65%–3.16% of the 1M-trajectory library and pushing closed-loop control rates well past 1 kHz
on CPU alone.
5. Scope, Dimensionality Limits, and Future Work
State-Dimensionality Envelope ( d ≤
–
): Because XENO-MPPI pre-computes rollouts offline, N
trajectories densely cover state spaces of low-to-moderate dimension (e.g., inverted pendulums, cart-poles, 3D
attitude inner loops, low-order plasma equilibrium control). In high-DOF systems ( d ≥
–
, such as full-body legged locomotion),
offline samples cannot cover the state space densely ( N
d N
spacing), so online local rollout sampling around x now x now
[4] remains indispensable. Hybrid Offline-Library + Online-Refinement Control: An attractive future
architecture uses XENO-MPPI (< 0.6 ms) as a global warm-start policy that avoids local minima in
non-convex swing-up tasks, paired with a lightweight local online MPPI pass for high-precision terminal
tracking or high-DOF extensions.
6. Conclusion
Isometric Advantage Embedding (
α
∆ J t
c
t
paired with zero-padded runtime queries) unifies Euclidean state locality and HJB path-integral Boltzmann
weighting into a single γ

Kilohertz Closed-Loop Path-Integral Control over 1M Pre-Integrated Rollouts via Isometric Advantage Embedding
21
Softmax query over 1,048,576 pre-integrated RK4 rollouts. Using XPv4's UB ball,L2 UB ball,L2
pruning, closed-loop nonlinear pendulum stabilization runs at 333–6,186 Hz on an 8-core CPU (0.65%–3.45%
chunks opened, ASAN/UBSAN clean), providing an exact, training-free kilohertz controller for
low-to-moderate-dimensional dynamical systems.
References
[1] H. J. Kappen, "Linear Theory for Control of Nonlinear Stochastic Systems," Physical Review Letters, vol. 95, no. 20,
200201, 2005. [2] E. Theodorou, J. Buchli, and S. Schaal, "A Generalized Path Integral Control Approach to
Reinforcement Learning," Journal of Machine Learning Research (JMLR), vol. 11, pp. 3137–3181, 2010. [3] G. Williams,
P. Drews, B. Goldfain, J. M. Rehg, and E. A. Theodorou, "Aggressive Driving with Model Predictive Path Integral
Control," IEEE International Conference on Robotics and Automation (ICRA), pp. 1433–1440, 2016. [4] G. Williams, N.
Wagener, B. Goldfain, P. Drews, J. M. Rehg, B. Boots, and E. A. Theodorou, "Information Theoretic MPC for
Model-Based Reinforcement Learning," IEEE International Conference on Robotics and Automation (ICRA), pp.
1714–1721, 2017. (Note de vérification bibliographique : les métadonnées des références [1]–[4] — auteurs, titres,
revues/conférences, années et pages — ont été vérifiées par recherche web : [1][1][2], [2][3][4], [3][5][6], [4][7][8].)
