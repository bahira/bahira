# Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels

*Source: RADIANCE.pdf (6 pages)*

Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels
1
Deterministic Zero-Variance Radiance Gathering and
Caustic Density Estimation over 1M Oriented Surfels
Romain Abdel-Aal · December 2026
Abstract
Monte Carlo path tracing suffers from high variance ("fireflies") on refractive caustics, whereas
classical photon mapping [1] trades unbiasedness for approximate k k -nearest-neighbor (kNN) spatial
lookups across kd-trees. We present XENO-RADIANCE-CAUSTIC, a deterministic, zero-variance
kernel radiance gather over N
pre-traced oriented surfels/photons embedded into 32D (3D hit position, surface normal, and
directional BRDF harmonics) with RGB spectral radiance stored as value vectors V t ∈ R
V t
∈R
. By querying each camera surface-hit point through XPv4's isometric Euclidean Softmax operator ( O
O
, γ
, UB ball,L2 UB ball,L2
) with an e −
e
tail cutoff, the gather evaluates the exact Gaussian kernel radiance integral over all 1,048,576
surfels—eliminating kNN truncation noise while reading the local caustic log-density directly via ln
Z
β
. On a Cornell-Box scene with a refractive caustic ring (r = 0.75, 8-core x86_64 AVX2 CPU,
-fsanitize=address,undefined clean), the gather opens an average of 6.297% of chunks, runs in
0.35–1.02 ms per surface-hit query, resolves the caustic ring peak RGB = (2.948, 2.392, 1.963)
cleanly, and matches an unpruned FP64 brute-force oracle to 6.05e-08 RGB error.

Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels
2
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction and Motivation
In global illumination, refractive caustics arise from narrow bundles of specular light paths concentrated onto
diffuse or glossy receivers. Purely stochastic path tracers struggle to sample these paths reliably, producing
persistent high-frequency noise. Jensen's two-pass photon mapping [1] resolves this by emitting photons
offline and estimating incoming radiance at camera hit points via spatial density estimation. However,
standard implementations rely on fixed-count k k -NN kd-tree queries that introduce discontinuous boundary
artifacts or miss distant smooth tails. Rather than approximating a fixed- k k neighborhood,
XENO-RADIANCE-CAUSTIC treats photon gathering as an exact continuous kernel Softmax expectation O
O
γ
) over 1,048,576 pre-traced oriented surfels, accelerated by XPv4's KD-Quickselect partitioning and isometric
triangle bound ( UB ball,L2 UB ball,L2
2. Formulation & Architecture
Surfel Encoding (32D Key + 3D Radiance Value): Each pre-traced photon/surfel t ∈
,
stores a 32D key K t K t
combining normalized 3D hit coordinates, surface normal alignment, and low-order directional BRDF
harmonics, paired with spectral RGB radiance V t ∈ R
V t

Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels
3
∈R
. Exact Isometry-Bounded Radiance Gather: At a primary camera surface hit point x hit x hit
, forming query Q
x hit
hit
and evaluating XPv4 O
O
γ
, inverse spatial/angular bandwidth β β ) yields: L r
x hit , ω o
∑ t
N −
exp
− β
I Q
x hit
− K t I
V t ∑ t
N −

Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels
4
exp
− β
I Q
x hit
− K t I
L r
hit
,ω o
∑
β
hit
t
I
∑
β
hit
t
I

Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels
5
t
while ln
Z
β
m best
ln
W
best
directly measures local caustic concentration. Certified Tail Cutoff: Using UB ball,L2 UB ball,L2
centered on quantized chunk/page centroids µ
^
B µ
^
B
, any surfel block below m best −
m best
contributes
e −
relative weight and is pruned deterministically.
3. Empirical Results (
N
Surfels, ASAN/UBSAN rc = 0) On a 1M-surfel Cornell-Box scene with a refractive caustic ring ( r
, KD+Bounds build time 743.54 ms): Probe Position ( x x ) Evaluated RGB Radiance Caustic ln
Z

Deterministic Zero-Variance Radiance Gathering and Caustic Density Estimation over 1M Oriented Surfels
6
β
Chunks Opened (O2_ch) CPU Latency / Query x = -1.35 (background) (0.866, 0.367, 0.230) 109.42 6.763%
1.02 ms x = -0.87 (caustic ring peak) (2.948, 2.392, 1.963) Peak concentration 6.413% 0.51 ms x = +0.45
(interior diffuse) (1.076, 0.971, 1.030) — 5.405% 0.35 ms Across the traversal, average chunk opening is
6.297% and maximum RGB discrepancy against an unpruned FP64 brute-force reference is 6.05e-08, with
zero Monte Carlo variance across repeated runs.
4. Scope and Limitations
Primary Visibility Separate: XENO-RADIANCE-CAUSTIC accelerates the surface radiance/caustic gather
given a primary ray-surface hit point x hit x hit
; primary ray-triangle intersection must still be performed first. Offline/Reference vs. Real-Time CPU Rates:
At 0.35–1.02 ms per hit query (~1,000–2,800 queries/sec on 8 CPU cores), the CPU kernel targets
deterministic offline reference rendering or sparse caustic validation rather than real-time 1080p 60 FPS pixel
shading (which requires GPU port or screen-space caching).
References
[1] H. W. Jensen, "Global Illumination using Photon Maps," Rendering Techniques '96 (Proc. 7th Eurographics Workshop on
Rendering), Springer, pp. 21–30, 1996.
