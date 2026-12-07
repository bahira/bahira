# Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patches

*Source: Data-Driven Subgrid-Scale LES Turbulence.pdf (6 pages)*

Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patch
1
Data-Driven Subgrid-Scale LES Turbulence Closure at
0.36 ms via Isometric Kernel Regression over 1M Eddy
Patches
Romain Abdel-Aal · December 2026
Abstract
Large Eddy Simulation (LES) of turbulent Navier-Stokes flows requires modeling the unresolved
subgrid-scale (SGS) stress tensor τ i j SGS τ ij SGS
and local energy backscatter. Classical closures such as Smagorinsky [1] and dynamic Germano
models [2] impose algebraic eddy-viscosity assumptions calibrated with empirical constants, while
neural closures add heavy forward-pass inference overhead per grid cell. We evaluate
XENO-TURBULENCE-LES, a non-parametric data-driven kernel-lookup SGS closure indexing N
pre-simulated multi-octave Kolmogorov ( E
k
∝ k −
) sheared eddy patches in R
R
alongside their ground-truth SGS stress tensors V t
τ t SGS ∈ R
V t
t SGS
∈R
. Using XPv4's isometric Euclidean Softmax expectation ( O
O
, γ

Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patch
2
, UB ball,L2 UB ball,L2
), each resolved-flow query patch predicts τ
^
SGS
,
, −
τ
^
SGS
against ground truth
,
, −
(0.84% relative error) in 0.36 ms (~2,778 queries/s on 8 CPU cores), opening 0.148% of chunks
(-fsanitize=address,undefined clean). We explicitly frame this method as a fast empirical kernel
surrogate parameterized by bandwidth β β rather than an assumption-free analytical closure.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Formulation: Kernel-Lookup SGS Surrogate
In filtered Navier-Stokes equations, the subgrid-scale stress τ i j SGS
u i u j ~ − u ~ i u ~ j τ ij SGS

Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patch
3
u i
u j
− u ~
i
u ~
j
depends non-linearly on local resolved velocity gradients and inertial-range cascade structure. Given a
pre-computed DNS/synthetic library of 1,048,576 local flow-feature patches
K t ∈ R
, τ t SGS
t
∈R
,τ t SGS
O
O
γ
, bandwidth parameter β β ) evaluates the Nadaraya-Watson kernel expectation: τ
^
SGS
K patch
∑ t
N −
exp

Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patch
4
− β
I K patch − K t I
τ t SGS ∑ t
N −
exp
− β
I K patch − K t I
τ
^
SGS
patch
∑
β
IK patch
−K t
I
∑
β
IK patch
−K t
I

Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patch
5
t SGS
while pruning 99.85% of distant eddy patches via UB ball,L2 UB ball,L2
and an e −
e
cutoff.
2. Empirical Results & Physical Scope (
N
32D Patches) Accuracy & Throughput: On 32D Kolmogorov-spectrum sheared patches (ASAN/UBSAN rc =
0), XPv4 recovers τ
^
SGS
,
, −
τ
^
SGS
vs. true
,
, −
(0.84% relative error), opening 0.148% of chunks in 0.36 ms. Explicit Modeling Caveats: Unlike purely
parameter-free exact equations, inverse temperature β β acts as an empirical smoothing hyperparameter
controlling bias-variance trade-off. Real Navier-Stokes flows across varying Reynolds numbers and
wall-bounded geometries cannot be uniquely determined by a 32D spectral energy profile alone;
training/indexing must include flow-regime invariants (e.g., invariants of the velocity-gradient tensor S i j , Ω i
j S ij
,Ω ij

Data-Driven Subgrid-Scale LES Turbulence Closure at 0.36 ms via Isometric Kernel Regression over 1M Eddy Patch
6
) and be validated a posteriori inside coupled LES solvers for numerical stability under backscatter.
References
[1] J. Smagorinsky, "General Circulation Experiments with the Primitive Equations," Monthly Weather Review, vol. 91, no.
3, pp. 99–164, 1963. [2] M. Germano, U. Piomelli, P. Moin, and W. H. Cabot, "A Dynamic Subgrid-Scale Eddy Viscosity
Model," Physics of Fluids A, vol. 3, no. 7, pp. 1760–1765, 1991.
