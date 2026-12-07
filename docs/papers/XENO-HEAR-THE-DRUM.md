# Orientation-Gauge Spectral Inversion and Quasi-Isospectral Ambiguity Quantification for Planar Membranes

*Source: XENO-HEAR-THE-DRUM.pdf (3 pages)*

Orientation-Gauge Spectral Inversion and Quasi-Isospectral Ambiguity Quantification for Planar Membranes
1
Orientation-Gauge Spectral Inversion and
Quasi-Isospectral Ambiguity Quantification for Planar
Membranes
Romain Abdel-Aal · December 2026
Abstract
Mark Kac's classic inverse spectral problem ("Can one hear the shape of a drum?") [1]—later
answered negatively in general by Gordon, Webb, and Wolpert [2]—asks to what extent a planar
domain's boundary can be inferred from its Dirichlet Laplacian eigenvalues
λ
, … , λ M
,…,λ M
. We formulate a fast Bayesian spectral inverter XENO-HEAR-THE-DRUM over N
star-shaped perturbed disks parameterized by
a
, b
, a
, b
,b
,a
,b
(32-eigenvalue spectra, 738.58 ms index build, -fsanitize=address,undefined clean). Even when the top
6 eigenvalues are truncated and remaining modes are corrupted by noise, active-mode XPv4 O

Orientation-Gauge Spectral Inversion and Quasi-Isospectral Ambiguity Quantification for Planar Membranes
2
O
γ
, β
) resolves the inverse posterior in 1.89 ms (13.098% chunks opened) while directly measuring the
quasi-isospectral ambiguity ensemble via N eff
N eff
. Crucially, we identify a rotational gauge degeneracy in Fourier boundary coordinates: rotating a
drum by ϕ ϕ transforms
a
, b
,b
by
ϕ
and
a
, b
,b
by

Orientation-Gauge Spectral Inversion and Quasi-Isospectral Ambiguity Quantification for Planar Membranes
3
ϕ
with zero eigenvalue change, causing unconstrained O
O
averaging to shrink reconstructed amplitudes toward zero (-0.0891 vs -0.1311) unless a canonical
orientation gauge (e.g., b
, a
≥
b
) is fixed prior to indexing.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] M. Kac, "Can One Hear the Shape of a Drum?," The American Mathematical Monthly, vol. 73, no. 4 (Part 2), pp. 1–23,
1966. [2] C. Gordon, D. L. Webb, and S. Wolpert, "One Cannot Hear the Shape of a Drum," Bulletin of the American
Mathematical Society, vol. 27, no. 1, pp. 134–138, 1992.
