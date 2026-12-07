# Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning

*Source: Sub-Millisecond Bayesian Hypocenter Inve.pdf (6 pages)*

Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning
1
Sub-Millisecond Bayesian Hypocenter Inversion Under
Sensor Dropouts via Active-Mask AABB-L2 Pruning
Romain Abdel-Aal · December 2026
Abstract
In earthquake early warning (EEW), rapid posterior hypocenter inversion
Lat , Lon , Depth , Mag
(Lat,Lon,Depth,Mag) over heterogeneous 3D crustal travel-time models typically relies on global grid
searches or Markov Chain Monte Carlo sampling [1], trading off latency against full uncertainty
quantification—particularly when seismic stations drop offline during strong shaking. We present
XENO-SEISMIC-LOCATOR, indexing N
pre-computed 3D crustal P/S travel-time vectors across 16 stations (870.56 ms parallel build).
Crucially, we show that simply zeroing out missing stations ( Q offline
Q offline
) in a standard Euclidean L2 index injects an unphysical penalty K t , offline
K t,offline
from offline sensors; instead, computing the Active-Mask AABB Distance ∑ s ∈ A max
, L B
s
− Q s , Q s − U B
s
∑ s∈A
B

Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning
2
s
,Q s
−U B
strictly over the runtime set A A of online stations achieves exact marginalization over arbitrary
station dropouts with zero index rebuild. On a 1M-hypocenter 3D benchmark with 3/16 stations
offline, XPv4 O
O
recovers the full Bayesian posterior mean and standard deviations in 0.42–1.05 ms (0.708%–6.316%
chunks opened, 4.26e-14 vs. FP64 brute force), while Dinkelbach selectivity separates the mainshock
from a +3.5× overlapping quarry blast/aftershock outlier (Lat: -73.2 -> -11.5 km toward -4.12 km).
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction & The Offline-Station Marginalization Trap
Probabilistic non-linear earthquake location (such as Lomax et al.'s NonLinLoc [1]) evaluates the posterior
probability density σ
m
∝ exp
− β
∑ s ∈ A
Q s − K t , s
β

Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning
3
∑ s∈A
s
−K t,s
over a 3D crustal travel-time grid, returning posterior hypocenter uncertainties
µ , σ
rather than a fragile point estimate. When 3/16 stations drop offline during an event, naive Euclidean L2
pruning ( UB ball,L2 UB ball,L2
) faces a subtle mathematical trap: setting Q s
Q s
for offline stations s ∉ A s∈
A leaves
− K t , s
K t , s
≠
t,s
t,s
I
, biasing the posterior toward hypocenters that happen to have small travel times at the broken stations!
Conversely, rebuilding the index on the 13 active stations forfeits sub-millisecond EEW latency.
2. Active-Mask AABB-L2 Bound & Dinkelbach Event Demixing
Let A ⊆
, … ,

Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning
4
denote the set of operational stations at trigger time. Because each block B B already stores outward-rounded
coordinate bounds
L B
s
, U B
s
B
B
per station s s , the exact minimum squared travel-time residual over B B restricted strictly to A A satisfies: d
A , min
Q , B
∑ s ∈ A max
, L B
s
− Q s , Q s − U B
s
I max
t ∈ B
− β
∑ s ∈ A

Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning
5
Q s − K t , s
≤ − β
d A , min
Q , B
d A,min
s∈A ∑
B
s
,Q s
−U B
I t∈B max
β
s∈A ∑
s
−K t,s
β
d A,min
This bound has zero bias from offline stations, requires zero index reconstruction, and executes O2 posterior
inversion in one parallel pass. When a high-amplitude interfering source (e.g., an overlapping +3.5× quarry
blast or secondary shock with known signature Q noise Q noise
) hijacks standard O

Sub-Millisecond Bayesian Hypocenter Inversion Under Sensor Dropouts via Active-Mask AABB-L2 Pruning
6
O
triggering, Dinkelbach iterates Q
λ
Q event − λ Q noise
event
−λQ noise
over active stations to isolate the primary mainshock.
3. Empirical Validation (
N
3D Hypocenters, 3/16 Offline) Full 16-Station Crustal Benchmark (0.42 ms, O2_ch = 0.708%): Recovers Lat
= -4.09 ± 0.87 km (true -4.12), Lon = 21.97 ± 1.31 km (true 21.50), Depth = 24.9 ± 1.6 km (true 26.0); under
+3.5× interfering shock, Dinkelbach restores localization from pirated Lat = -73.2 km to -11.5 km.
Independent Active-Mask Verification (13/16 online stations, beta = 4.0, 1M hypocenters): Opening 6.316%
(4,139 / 65,536) chunks in 1.05 ms, matching the active-only FP64 brute-force oracle to 4.26e-14 and yielding
Lat = -4.14, Lon = 21.73, Depth = 25.24 km.
References
[1] A. Lomax, A. Michelini, and A. Curtis, "Earthquake Location, Direct, Global-Search Methods," in Encyclopedia of
Complexity and Systems Science, Springer, 2009/2014.
