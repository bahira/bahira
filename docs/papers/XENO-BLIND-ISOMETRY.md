# Zero-Overhead Isometry-Preserving Search via O

*Source: XENO-BLIND-ISOMETRY.pdf (2 pages)*

Zero-Overhead Isometry-Preserving Search via O
1
Zero-Overhead Isometry-Preserving Search via O
D
Rotation Invariance of Euclidean Ball Bounds Author: Romain Abdel-Aal Date: December 2026
Abstract
When offloading large vector indices to semi-trusted servers, standard symmetric encryption prevents
geometric pruning, while fully homomorphic encryption incurs prohibitive latency. We analyze
XENO-BLIND-ISOMETRY, applying a secret orthogonal rotation R ∈ O
to transform all 1,048,576 keys ( K ~ t
R K t K ~
t
t
) and runtime queries ( Q ~
R Q Q ~
) prior to XPv4 indexing. Because Euclidean distances, inner products, centroids, and radii are strictly
O
-invariant, we prove and verify that UB ball,L2 UB ball,L2
remains identically invariant (0.00e+00 bound shift) without access to R R . At N
(64D, ASAN/UBSAN rc = 0), the rotated server matches plaintext retrieval bit-for-bit on argmax
(720203 == 720203), achieves I ∆ ln
Z I
×
−
and I ∆ E
V

Zero-Overhead Isometry-Preserving Search via O
2
I
, and preserves pruning selectivity (3.136% vs 3.130% chunks opened; 2.25 ms vs 1.37 ms)—noting
that UB_box (AABB) is axis-aligned and not rotation-invariant. Security Boundary: Consistent with
established analyses of distance-preserving and scalar-product-preserving encryption (e.g., Wong et
al.'s ASPE [1]), fixed O
rotation hides raw coordinates against passive storage inspection only: it leaks the full pairwise Gram
matrix K K I KK I
and can be inverted via Procrustes/linear solve if ≥
plaintext-ciphertext pairs are compromised. It is therefore positioned strictly as zero-overhead
isometry-preserving coordinate obfuscation for semi-trusted offloading, not semantic IND-CPA
encryption.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] W. K. Wong, D. W. Cheung, B. Kao, and N. Mamoulis, "Secure kNN Computation on Encrypted Databases," Proceedings
of the ACM SIGMOD International Conference on Management of Data, pp. 139–152, 2009.
