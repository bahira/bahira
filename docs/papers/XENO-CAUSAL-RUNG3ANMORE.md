# Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual Inference

*Source: XENO-CAUSAL-RUNG3ANMORE.pdf (11 pages)*

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
1
Exact 1M-Entry Non-Parametric Kernel Memory,
Symbolic FHRR Cleanup, and Amortized Pearl Rung-3
Counterfactual Inference
Romain Abdel-Aal · December 2026
Abstract
Three distinct pillars of intelligent systems—non-parametric mixture memories, Vector Symbolic
Architectures (VSAs), and Structural Causal Model (SCM) counterfactual reasoning—share a common
computational bottleneck at N
scale: evaluating exact Softmax or argmax queries across N
stored prototypes, symbolic atoms, or pre-simulated latent worlds without degrading into coarse
approximations or O
-capacity crosstalk. We unify all three workloads atop XPv4's quantized dual-bound BVH ( UB box ∩
UB ball UB box
∩UB ball
and isometric UB ball,L2 UB ball,L2
) on an 8-core x86_64 AVX2 CPU (-fsanitize=address,undefined clean): Non-Parametric
1M-Prototype Kernel Memory (XENO-MOE): Unlike parametric Mixtral/DeepSeek MLP experts, we
evaluate exact Nadaraya-Watson kernel regression over
static
K t ∈ R
, V t ∈ R
t
∈R
,V t
∈R
prototypes (3.636% chunks opened, 7.98 ms/token), cutting test MSE by 14.75× (0.08966 -> 0.00608)
relative to 256 prototypes, while isolating target skills against interference via zero-gradient
Dinkelbach selectivity. 1M-Atom S O

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
2
FHRR Symbolic Cleanup Memory (XENO-VSA): Using unitary Fourier Holographic Reduced
Representation (FHRR) binding in S O
paired with XPv4 as an exact
-atom cleanup memory prevents capacity crosstalk in 3-hop compositional deduction (16/16 exact at
25.54 ms/hop, 33.74% chunks opened) and supports Dinkelbach AST-depth parsimony (depth 9 -> 1).
Amortized Rung-3 Counterfactual Inference (XENO-CAUSAL-RUNG3): Over
pre-simulated SCM worlds
X obs , t , Y do
d
, t
obs,t
,Y
, a single isometric O
O
pass executes Bayesian Abduction over hidden confounders and Counterfactual Prediction across all
interventions simultaneously (err = 1.30e-14–3.55e-08 vs. FP64, 2.66%–14.53% chunks opened,
1.14–57.55 ms), automatically separating confounded toxicity from true causal benefit.

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
3
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction
At N
entries, three seemingly unrelated workloads collapse to the same two exact vector operators—argmax ( O
O
) and Gibbs/Softmax expectation ( O
O
Large-Scale Kernel Memory: Scaling Nadaraya-Watson prototype regression [1] from
entries to
prototypes sharply reduces approximation bias on complex manifolds, provided O
O

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
4
evaluates the dense kernel in milliseconds rather than scanning all
entries. Symbolic Cleanup Memory in VSAs: In Plate's Holographic Reduced Representations (HRR / FHRR)
[2], bundling too many bound pairs into one fixed-width vector destroys retrieval via O
K
D
crosstalk. Separating binding/unbinding in S O
from an exact
-atom XPv4 cleanup memory eliminates crosstalk during multi-hop deduction. Rung-3 Counterfactuals:
Answering Pearl's third rung ("What would happen under do
D
d
given observed features X obs
x ∗ X obs
∗
, accounting for hidden confounders U U ?") [3] requires Abduction ( P
U I X obs
x ∗
obs
∗
), Action ( do

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
5
D
d
), and Prediction. For a known SCM, pre-simulating
latent worlds turns Abduction-Action-Prediction into one exact likelihood-weighted O
O
lookup.
2. Formulations
2.1 Non-Parametric 1M-Prototype Kernel Memory (XENO-MOE)
We emphasize explicitly that each entry t ∈
,
is a static prototype pair
K t ∈ R
, V t ∈ R
t
∈R
,V t
∈R
—not a stateful parametric MLP expert. Under XPv4's isometric kernel ( γ
, UB ball,L2 UB ball,L2
), token output y
Q
E β

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
6
V t
β
t
implements exact Gaussian kernel regression [1]. To prevent interference between an anchor task ( Q anchor
Q anchor
) and a target task ( Q target Q target
) without gradient updates, Dinkelbach selectivity maximizes I Q target , K t I I Q anchor , K t I
c
IQ anchor
,K t
IQ target
,K t
I
in 1–3 linear queries.
2.2 Exact
S O
FHRR Cleanup Memory (XENO-VSA) Each symbolic atom a t ∈ R
a t
∈R
consists of 31 unit-modulus complex phasors ( e i θ t , k e iθ t,k
) plus 2 padding dimensions (Fourier HRR [2]). Binding (z = a b) and exact unitary unbinding (a = z conj(b))
operate element-wise in O
D
without information loss. Storing

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
7
atomic symbols inside XPv4 instead of superposing them into a single vector prevents crosstalk: Exact
Multi-Hop Deduction ( O
O
): Each hop unbinds a relation role and queries the 1M-atom XPv4 cleanup memory. Beam Propagation ( O
O
): Weighted superpositions preserve multiple hypotheses across hop 1 whenever hop 2's relation edge uniquely
selects the consistent path. Occam Parsimony (Dinkelbach): Appending AST depth d t d t
lets Dinkelbach select minimal-depth proofs (depth 9 -> 1) with zero index rebuild.
2.3 Amortized SCM Counterfactuals (XENO-CAUSAL-RUNG3)
Given a Structural Causal Model X obs
f X
U , I X
X obs
X
X
and structural outcomes Y do
d
f Y
U , d
Y
Y

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
8
over hidden confounders U U , we draw N
Monte Carlo worlds offline, indexing K t
X obs , t K t
obs,t
alongside counterfactual outcomes V t
Y do
d
, t , Tox do
d
, t
d
D trt −
V t
,Tox
D trt
. Given a patient observation x ∗ x ∗
with Gaussian likelihood ( γ
, β
σ obs

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
9
obs
O
O
pass computes: E
Y do
d
I X obs
x ∗
∑ t exp
− β
I x ∗ − X obs , t I
Y do
d
, t ∑ t exp
− β
I x ∗ − X obs , t I
E
IX obs

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
10
∗
∑ t
β
Ix ∗ −X obs,t
I
∑ t
β
Ix ∗ −X obs,t
I
jointly executing Abduction, Action, and Prediction across all interventions simultaneously.
3. Empirical Results (
N
, ASAN/UBSAN rc = 0) System (1,048,576 Entries) Configuration Exactness vs. FP64 / Ground Truth
Chunks Opened CPU Latency XENO-MOE (Kernel Memory) 64D -> 8D, 1,024 nonlinear tasks MSE
0.08966 -> 0.00608 (14.75× lower vs 256); Dinkelbach Task 2 isolated 3.636% 7.983 ms XENO-VSA ( S O
Cleanup) 64D, 3-hop + 10% noise; Occam AST 16/16 exact; Beam Neff = 19,472 -> #50019; depth 9 -> 1
(#1048574) 33.74% ( O
O
XENO-CAUSAL-RUNG3 (3 Confounders) Original 1M SCM benchmark err = 3.55e-08 (Neff = 39.0);
selects do(Drug 2) (B/R = 7.38) over toxic Drug 1 (0.97) 2.658% 57.55 ms XENO-CAUSAL-RUNG3
(Verification)† 4D obs, 3 confounders, beta=120 err = 1.30e-14 (Neff = 1287.7); do(Drug 2): Cure 0.945, Tox
0.032 vs Drug 1: Tox 0.952 14.532% 1.14 ms († Independently verified in C/OpenMP on an 8-core AVX2
node.)
4. Scope and Physical Boundaries
Isotropic Opening in XENO-VSA: Because random unit-modulus vectors in S O

Exact 1M-Entry Non-Parametric Kernel Memory, Symbolic FHRR Cleanup, and Amortized Pearl Rung-3 Counterfactual
11
are nearly orthogonal in 64D, 33.74% of chunks remain open during O
O
cleanup—still ~3× faster than brute force, though far denser than clustered manifolds (< 4%). Additionally, O
O
beam propagation relies on a sparse consistent downstream relation graph (since 19,472 unstructured random
unit vectors in 64D have superposition SNR
≈
Dimensionality Limits in XENO-CAUSAL-RUNG3: Exact SCM abduction over 10^6 offline worlds requires
low-to-moderate observed biomarker dimensionality ( d obs I
–
d obs
) so that N eff N eff
remains statistically meaningful, as well as prior specification of the causal SCM equations.
References
[1] E. A. Nadaraya, "On Estimating Regression," Theory of Probability and Its Applications, vol. 9, no. 1, pp. 141–142, 1964;
G. S. Watson, "Smooth Regression Analysis," SankhyI, vol. 26, pp. 359–372, 1964. [2] T. A. Plate, "Holographic
Reduced Representations," IEEE Transactions on Neural Networks, vol. 6, no. 3, pp. 623–641, 1995. [3] J. Pearl and D.
Mackenzie, The Book of Why: The New Science of Cause and Effect, Basic Books, 2018; J. Pearl, Causality, 2nd ed.,
Cambridge University Press, 2009.
