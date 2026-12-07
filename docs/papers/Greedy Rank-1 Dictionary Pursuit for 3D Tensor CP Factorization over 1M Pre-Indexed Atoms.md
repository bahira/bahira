# Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP Factorization over 1M Pre-Indexed Atoms

*Source: Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP Factorization over 1M Pre-Indexed Atoms.pdf (2 pages)*

Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP Factorization over 1M Pre-Indexed Atoms
1
Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP
Factorization over 1M Pre-Indexed Atoms
Romain Abdel-Aal · December 2026
Abstract
Unlike matrix SVD, computing the best rank-1 approximation and spectral norm of a 3rd-order tensor
T
R I
J
K
in CANDECOMP/PARAFAC (CP) decomposition is NP-hard in general [1]. Rather than solving
continuous alternating least squares from scratch per residual, we explore discrete greedy rank-1
matching pursuit over a fixed library of N
normalized rank-1 4×4×4 tensors ( u ⊗ v ⊗ w
R
) indexed by XPv4 ( O
O
, γ
, paired positive/negative probes). Over 4 greedy pursuit steps on a dense rank-3 target tensor (
T
F
F
, -fsanitize=address,undefined clean), the engine explains 93.02% of tensor energy (19.3644 -> 8.7836
-> 3.4915 -> 1.8096 -> 1.3512) in 38.44 ms total (~4.8 ms per BVH query). We emphasize that
discrete 1M-atom lookup approximates the continuous S
S

Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP Factorization over 1M Pre-Indexed Atoms
2
S
S
spectral norm up to dictionary discretization rather than solving exact continuous NP-hard tensor
optimization.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] T. G. Kolda and B. W. Bader, "Tensor Decompositions and Applications," SIAM Review, vol. 51, no. 3, pp. 455–500,
2009.
