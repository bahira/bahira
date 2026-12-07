# Repulsive Partition-Function Ascent (

*Source: Repulsive Partition-Function Ascent.pdf (2 pages)*

Repulsive Partition-Function Ascent (
1
Repulsive Partition-Function Ascent (
x ln
Z
x
lnZ ) for Hyperspherical Blind-Spot Discovery Author: Romain Abdel-Aal Date: December 2026
Abstract
Modern continuous Hopfield networks [1] descend the energy E
x
β
ln
Z
β , x
toward stored patterns via fixed-point updates x I E β
K t
xIE β
t
. Inverting the sign of the partition gradient yields repulsive anti-Hopfield ascent: x k
Π S D
x k
η
E β
K t
x k
x
S
k

Repulsive Partition-Function Ascent (
2
β
t
k
which repels an adversarial probe simultaneously from all N
stored representations on S
S
to locate deep out-of-distribution topological voids ("Chebyshev holes"). Across 18 repulsive steps
starting inside a dense cluster of 64 hyperspherical modes (1,048,576 points in R
R
, -fsanitize=address,undefined clean), exact nearest-neighbor distance
m best
best
expands 7.92× (0.1646 -> 1.3039) while log-density drops from +9.13 to -7.91. We explicitly
document the physical pruning boundary of void-hunting: once the probe enters empty interstitial
space equidistant from surrounding clusters, exact tail summation opens 96.9% -> 100.0% of chunks
(9.08 -> 201.57 ms/step, 948.41 ms total), matching full parallel AVX2 throughput.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] H. Ramsauer, B. Schäfl, J. Lehner, P. Seidl, M. Widrich, L. Gruber, M. Holzleitner, T. Adler, D. Kreil, M. K. Kopp, G.
Klambauer, J. Brandstetter, and S. Hochreiter, "Hopfield Networks is All You Need," International Conference on
Learning Representations (ICLR), 2021 (arXiv:2008.02217).
