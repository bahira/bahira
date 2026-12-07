# Coarse-Grained Statistical Phase-Space Atlas for 1M Symplectic Three-Body Gravitational Encounters

*Source: XENO-3BODY-CHAOS.pdf (5 pages)*

Coarse-Grained Statistical Phase-Space Atlas for 1M Symplectic Three-Body Gravitational Encounters
1
Coarse-Grained Statistical Phase-Space Atlas for 1M
Symplectic Three-Body Gravitational Encounters
Romain Abdel-Aal · December 2026
Abstract
Binary-single and three-body gravitational scattering exhibits fractal basin boundaries separating
chaotic long-lived resonant capture from prompt hyperbolic ejection [1]. Mapping statistical ejection
probabilities and closest-approach distributions across impact parameters traditionally requires
repeating dense Monte Carlo ensembles per query. We construct XENO-3BODY-CHAOS,
pre-integrating N
symplectic three-body encounters (640.55 ms BVH build, -fsanitize=address,undefined clean) indexed
by encounter initial conditions alongside ejection indicators and minimum periapsis r min
r min
in V t V t
. Querying arbitrary impact parameters b imp b imp
via XPv4's isometric O
O
kernel ( γ
, UB ball,L2 UB ball,L2
) resolves coarse-grained local outcome statistics in 0.56–0.88 ms (6.012% chunks opened)—cleanly
delineating the transition from high-ejection outer wings ( b imp
−
→ P
Ejection
b imp
=−0.80→P(Ejection)=0.908 , E
r min
min

Coarse-Grained Statistical Phase-Space Atlas for 1M Symplectic Three-Body Gravitational Encounters
2
; b imp
→ P
b imp
=+0.95=0.838
) to the central resonant capture basin ( b imp
→ P
Ejection
b imp
=+0.20→P(Ejection)=0.153 , E
r min
min
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Formulation & Physical Interpretation
Following Hut and Bahcall's statistical scattering paradigm [1], each of the N
pre-integrated symplectic trajectories maps an initial configuration key K t K t
to final outcome indicators V t

Coarse-Grained Statistical Phase-Space Atlas for 1M Symplectic Three-Body Gravitational Encounters
3
I eject , r min
V t
eject
,r min
. Evaluating XPv4 O
O
γ
, bandwidth parameter β β ) computes a locally smoothed statistical measure over neighboring trajectories in
phase space: P
^
β
Ejection I b imp
∑ t
N −
exp
− β
I Q
b imp
− K t I

Coarse-Grained Statistical Phase-Space Atlas for 1M Symplectic Three-Body Gravitational Encounters
4
I eject , t ∑ t
N −
exp
− β
I Q
b imp
− K t I
P
^
β
(EjectionIb imp
∑
β
imp
t
I
∑
β
imp

Coarse-Grained Statistical Phase-Space Atlas for 1M Symplectic Three-Body Gravitational Encounters
5
t
I
eject,t
Physical Boundary (Fractal Measure vs. Deterministic Orbit): Because chaotic three-body resonant basins are
fractal at arbitrarily fine scales, a finite- β β Gaussian kernel lookup yields a coarse-grained statistical
probability across a neighborhood of scale ∼
β
β
, rather than predicting the deterministic final state of an individual chaotic orbit inside a resonant tangle.
2. Empirical Basin Scan (
N
Encounters, ASAN/UBSAN rc = 0) Impact Parameter b imp b imp
P
Ejection
P(Ejection) Mean Periapsis E
r min
min
Chunks / Latency Physical Regime -0.80 0.908 0.113 6.012% | 0.56 ms Prompt flyby / ejection wing -0.15
0.270 0.209 — Resonant capture basin +0.20 0.153 0.262 0.88 ms Deep capture basin +0.95 0.838 0.124 0.72
ms Prompt ejection wing
References
[1] P. Hut and J. N. Bahcall, "Binary-Single Star Scattering. I. Numerical Experiments for Equal Masses," The Astrophysical
Journal, vol. 268, pp. 319–341, 1983.
