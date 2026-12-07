# Zero-MCMC Exoplanet Transmission Retrieval Under Saturated Detector Bands via Active-Mask Dual BVH

*Source: Zero-MCMC Exoplanet Transmission Retriev.pdf (4 pages)*

Zero-MCMC Exoplanet Transmission Retrieval Under Saturated Detector Bands via Active-Mask Dual BVH
1
Zero-MCMC Exoplanet Transmission Retrieval Under
Saturated Detector Bands via Active-Mask Dual BVH
Romain Abdel-Aal · December 2026
Abstract
Bayesian retrieval of atmospheric molecular abundances ( H
O , CH
, CO
H
O,CH
,CO
) and equilibrium temperature ( T eq T eq
) from infrared exoplanet transmission spectra [1] typically requires hours of nested sampling over
radiative-transfer forward models. Pre-indexing N
radiative-transfer spectra (64 JWST bands spanning 0.6–5.3 µm) in XPv4 enables millisecond
posterior retrieval, provided missing or saturated detector bands are marginalized cleanly. We show
that zeroing saturated bands in a standard L2 query (Q_sat = 0) creates a severe physical bias when
saturation overlaps an absorption feature: masking 8 channels (18..25, 1.94–2.46 µm) directly over the
2.3 µm CH
CH
band drives retrieved log
CH
off by
dex
T eq T eq

Zero-MCMC Exoplanet Transmission Retrieval Under Saturated Detector Bands via Active-Mask Dual BVH
2
off by 437 K (816 K vs. 1253 K). Replacing zero-padding with Active-Mask AABB-L2 pruning strictly
over unmasked detector channels eliminates the bias completely (log[CH4] = -2.20 ± 0.15, Teq =
1245 ± 40 K), reduces chunk opening 12.7× (14.77% -> 1.16%), and cuts CPU retrieval latency to
1.26 ms (4.23e-05 vs. FP64 oracle, -fsanitize=address,undefined clean).
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] N. Madhusudhan, "Exoplanetary Atmospheres: Key Insights, Challenges, and Prospects," Annual Review of Astronomy
and Astrophysics, vol. 57, pp. 617–663, 2019 (arXiv:1904.03190). Paper 25: Repulsive Partition-Function Ascent (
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

Zero-MCMC Exoplanet Transmission Retrieval Under Saturated Detector Bands via Active-Mask Dual BVH
3
Π S D
x k
η
E β
K t
x k
x
S
k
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

Zero-MCMC Exoplanet Transmission Retrieval Under Saturated Detector Bands via Active-Mask Dual BVH
4
(9.08 -> 201.57 ms/step, 948.41 ms total), matching full parallel AVX2 throughput.
References
[1] H. Ramsauer, B. Schäfl, J. Lehner, P. Seidl, M. Widrich, L. Gruber, M. Holzleitner, T. Adler, D. Kreil, M. K. Kopp, G.
Klambauer, J. Brandstetter, and S. Hochreiter, "Hopfield Networks is All You Need," International Conference on
Learning Representations (ICLR), 2021 (arXiv:2008.02217).
