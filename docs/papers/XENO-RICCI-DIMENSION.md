# Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition Functions

*Source: XENO-RICCI-DIMENSION.pdf (10 pages)*

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
1
Fast Local Intrinsic Dimension Estimation and
Out-of-Distribution Detection via Dual-Scale Gaussian
Partition Functions
Romain Abdel-Aal · December 2026
Abstract
Estimating the local intrinsic dimension (LID) of high-dimensional point clouds is central to manifold
learning, generative model evaluation, and out-of-distribution (OOD) detection. Classical
nearest-neighbor estimators such as Levina-Bickel MLE [1] and Grassberger-Procaccia correlation
dimension [2] require finding exact k k -nearest neighbors or counting pairs across multiple radii at O
N
cost per query. We present a continuous Gaussian-kernel formulation using two evaluations of XPv4's
isometric Euclidean partition function ln
Z
σ , x
ln
∑ t
N −
exp
− I x − K t I
σ
t
I
γ

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
2
, UB ball,L2 UB ball,L2
) at bandwidths σ
σ
σ
: d
x
ln
Z
σ
, x
− ln
Z
σ
, x
ln
σ
− ln
σ
d
lnσ
−lnσ

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
3
Across N
points spanning four embedded submanifolds ( d ∈
,
,
,
⊂ R
), XPv4 recovers d
,
,
,
d
in 6.48–7.36 ms per query (20.96%–25.00% chunks opened, -fsanitize=address,undefined clean),
while flagging off-manifold OOD queries via abrupt density collapse (ln Z = -173.81 in 3.01 ms). We
also derive and verify the exact finite-sample scaling window ( neighbor spacing I σ
σ
I curvature radius neighbor spacingIσ
Icurvature radius ), showing how sparse under-sampling at d
biases d

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
4
^
d
^
upward (11.45) when σ
σ
falls below inter-point spacing.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Formulation: From Gaussian Partition Scaling to Intrinsic Dimension
For a point x x lying in the interior of a d d -dimensional smooth submanifold M d ⊂ R D M d ⊂R D
sampled with locally smooth density ρ
x
, the unnormalized Gaussian partition function at bandwidth σ σ satisfies: Z
σ , x
∑ t
N −
exp

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
5
− I x − K t I
σ
≈ ρ
x
∫ R d e − I u I
σ
d d u
ρ
x
π
d
σ d
∑
Ix−K t
I
R d
e −IuI
d d

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
6
σ d
Taking logarithms across two nearby scales σ
σ
σ
eliminates the unknown local density ρ
x
and normalization constant: d
x
ln
Z
σ
, x
− ln
Z
σ
, x
ln
σ
− ln
σ
I d

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
7
as δ nn I σ
σ
I R curv
d
lnσ
−lnσ
(as δ
nn
Iσ
IR curv
(Terminological note: d
x
d
measures local correlation/intrinsic dimension [1, 2]; scalar Ricci curvature enters only at the next-order O
σ
expansion of ln
Z lnZ

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
8
Using XPv4's isometric Euclidean bound ( UB ball,L2 UB ball,L2
) with e −
e
cutoff computes both ln
Z
σ
, x
and ln
Z
σ
, x
directly over 1,048,576 points in 64D without building a separate k k -NN index for each bandwidth.
2. Empirical Results & Finite-Sample Scaling Boundary (
N
On 1,048,576 points partitioned evenly (262,144 points per submanifold) across four separated submanifolds
of true intrinsic dimensions d ∈
,
,
,
in R
R

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
9
σ
σ
, σ
σ
Test Point / Submanifold True Dim d d Estimated d
x
d
Chunks Opened (O2_ch) CPU Latency Manifold 0 (dense interior) 2 1.99 (2.018†) 25.00% 7.36 ms Manifold
1 (dense interior) 4 3.97 (3.872†) 24.41% 7.23 ms Manifold 2 (dense interior) 6 5.97 22.96% 6.75 ms
Manifold 3 (dense interior) 8 7.62 20.96% 6.48 ms OOD Void Probe 0 (empty space) ln Z(s1) = -173.81
Minimal 3.01 ms († Independent verification in R^64; note that O2_ch ≈ 21%–25% matches the
single-submanifold fraction 1/4 = 25%.) Verified Finite-Sample Sparsity Limit: When 262,144 points are
spread over a large volume such as
−
,
(volume
, mean inter-point spacing
≈
I σ

Fast Local Intrinsic Dimension Estimation and Out-of-Distribution Detection via Dual-Scale Gaussian Partition
10
σ
σ
falls inside the discrete inter-sample void (ln Z(0.08) = -7.31 vs ln Z(0.13) = -1.75), biasing our independent
verification run upward to d
d
. Accurate estimation requires choosing σ
σ
comfortably above the local nearest-neighbor spacing δ nn δ nn
while remaining below manifold boundary/curvature scales.
References
[1] E. Levina and P. J. Bickel, "Maximum Likelihood Estimation of Intrinsic Dimension," Advances in Neural Information
Processing Systems (NeurIPS), vol. 17, pp. 777–784, 2004. [2] P. Grassberger and I. Procaccia, "Characterization of
Strange Attractors," Physical Review Letters, vol. 50, no. 5, pp. 346–349, 1983.
