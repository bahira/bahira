# Pointwise Thermodynamic Rate-Distortion Evaluation via Single-Pass Boltzmann Partitioning

*Source: XENO-SHANNON-RD.pdf (3 pages)*

Pointwise Thermodynamic Rate-Distortion Evaluation via Single-Pass Boltzmann Partitioning
1
Pointwise Thermodynamic Rate-Distortion Evaluation
via Single-Pass Boltzmann Partitioning
Romain Abdel-Aal · December 2026
Abstract
Evaluating empirical Rate-Distortion tradeoffs R
D
across massive codebooks traditionally requires computing full N N -way distortion tables across
sweeping Lagrange multipliers β β . Using XPv4's isometric Euclidean O
O
operator ( γ
, ln
Z
β
β
Score
β
S
β
lnZ(β)=βIScoreI β
), we show that a single pass over N
unit-norm codewords in R
R
recovers exact pointwise squared-error distortion D
β
x
ln

Pointwise Thermodynamic Rate-Distortion Evaluation via Single-Pass Boltzmann Partitioning
2
Z
S
β
β
and the pointwise Blahut-Arimoto [1] conditional rate relative to a uniform codebook prior R
β
ln
N
S
β
ln
D KL
p β
⋅ I x
Unif
KL
β
(⋅Ix)IUnif) to 10^-15 machine precision (1.33e-15 distortion error, 3.55e-15 bit-rate error). Across β
,
(1,048,576 × 32D), distortion drops monotonically from 0.30945 (R = 0.01 bits, N eff
N eff
) to 0.05117 (R = 10.20 bits, N eff
N eff
, 4.62 ms, 63.61% chunks opened). We highlight two precise theoretical caveats: (i) R
β

Pointwise Thermodynamic Rate-Distortion Evaluation via Single-Pass Boltzmann Partitioning
3
equals true Shannon R
D
only in expectation over source samples x x when the induced marginal reconstruction distribution is
uniform; and (ii) at low β β (2.0–25.0), high N eff N eff
forces ~100% chunk evaluation, restricting BVH pruning gains to high-rate regimes ( β I
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] R. E. Blahut, "Computation of Channel Capacity and Rate-Distortion Functions," IEEE Transactions on Information
Theory, vol. 18, no. 4, pp. 460–473, 1972.
