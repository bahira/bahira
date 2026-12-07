# Zero-Epoch Local Kernel Ridge Regression and Non-Linear Classification via Dual-BVH Frontier Extraction

*Source: Zero-Epoch Local Kernel Ridge Regression.pdf (1 pages)*

Zero-Epoch Local Kernel Ridge Regression and Non-Linear Classification via Dual-BVH Frontier Extraction
1
Zero-Epoch Local Kernel Ridge Regression and
Non-Linear Classification via Dual-BVH Frontier
Extraction
Abstract
In Bottou and Vapnik's local learning paradigm [1], fitting a lightweight local model strictly on the
immediate neighborhood of a test query avoids global gradient descent while capturing non-linear
decision boundaries—provided exact neighbor extraction over
 points runs in milliseconds.
We evaluate two zero-epoch local kernel learners built atop XPv4's isometric Euclidean BVH
(524–780 ms parallel index build, -fsanitize=address,undefined clean) against Adam-trained ReLU
MLPs across
 training points in
:
• Local RBF Kernel Ridge Regression (XENO-LOCAL-KRR): extracting top- (
) active frontier
neighbors around
 and solving
 on the fly achieves Test MSE 0.00619 in 7.86
ms/query, outperforming both O2 Nadaraya–Watson averaging (0.01304) and a 1,200-step Adam ReLU
MLP (0.04238, 6.9× lower error).
• 64-Class Intertwined Spiral Classification: evaluating exact O2 Boltzmann class posteriors (
)
across 64 intertwined non-linearly-separable spiral arms (4 × 16 arms in 32D) achieves 100.0% (64/64)
test accuracy in 6.52 ms/query vs. 90.6% (58/64) for a 1,000-step Adam 32 → 64 → 64 MLP (548.2 ms
training).
Implementation note: our prototype collects up to 256 frontier candidates sequentially up to
;
replacing that fixed scan cap with a thread-local top- heap during O2 guarantees exact global top-
selection even when more than 256 chunks survive.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] L. Bottou and V. Vapnik, "Local Learning Algorithms," Neural Computation, vol. 4, no. 6, pp. 888–900, 1992.
