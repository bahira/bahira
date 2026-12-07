# Exact Continuous-Query Retrieval over 100M 64-Bit Bipolar Vectors in 768 MiB via Dual Bitmask ∩ ∩ Weighted Hamming Bounds

*Source: Exact Continuous-Query Retrieval over 100M.pdf (3 pages)*

Exact Continuous-Query Retrieval over 100M 64-Bit Bipolar Vectors in 768 MiB via Dual Bitmask ∩ ∩ Weighted Ham
1
Exact Continuous-Query Retrieval over 100M 64-Bit
Bipolar Vectors in 768 MiB via Dual Bitmask ∩ ∩
Weighted Hamming Bounds
Romain Abdel-Aal · December 2026
Abstract
Binary hashing (e.g., SimHash [1]) compresses 64D embeddings into 8-byte signatures (768 MiB for
100.66M vectors), yet exact asymmetric scoring against continuous floating-point queries Q
R
typically requires scanning all N N entries. We present XENO-100M-BITBUCKET, organizing N
(96 × 2^{20}) 64-bit bipolar vectors via an in-place parallel MSD radix sort into Super-Pages (256)
and Chunks (16) bounded by the intersection of two exact algebraic upper bounds: Bitwise
Optimal-Corner Bound ( UB bitmask UB bitmask
): Storing block AND/OR masks (a, o), the exact optimal reachable 64-bit vector inside
a , o
for query sign mask q pos q pos
iff Q d
Q d
) evaluates in one bitwise expression k opt
q pos & o
I
∼ q pos & a
k opt
pos
pos
. Weighted Hamming-Ball Bound ( UB hamming UB hamming
): Given majority centroid c c and maximum Hamming radius R H R H

Exact Continuous-Query Retrieval over 100M 64-Bit Bipolar Vectors in 768 MiB via Dual Bitmask ∩ ∩ Weighted Ham
2
,
Q , k t
Q , c
i
R H I Q I
i
t
R H
IQI
strictly. Paired with an 8-byte exact query LUT, exact argmax ( O
O
) and Gibbs partition evaluation ( O
O
, β
) over 100,663,296 SimHash-clustered vectors (4,096 anchors with
-bit perturbations) open only 3.108% ( O
O
O
O
) of chunks in 41.61 ms on an 8-core x86_64 CPU (768 MiB data footprint, m_err = 0.00, logZ_err =
1.42e-14 vs. unpruned brute force, -fsanitize=address,undefined clean). Pruning efficiency assumes

Exact Continuous-Query Retrieval over 100M 64-Bit Bipolar Vectors in 768 MiB via Dual Bitmask ∩ ∩ Weighted Ham
3
clustered binary manifolds; uniform random 64-bit streams cannot be substantially contracted by MSD
sorting.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] M. S. Charikar, "Similarity Estimation Techniques from Rounding Algorithms," Proc. 34th Annual ACM Symposium on
Theory of Computing (STOC), pp. 380–388, 2002.
