# Sub-Millisecond Orbital Conjunction Screening Across 1M Keplerian Trajectories via Isometric Dual BVH

*Source: XENO-KESSLER-ORBIT.pdf (2 pages)*

Sub-Millisecond Orbital Conjunction Screening Across 1M Keplerian Trajectories via Isometric Dual BVH
1
Sub-Millisecond Orbital Conjunction Screening Across
1M Keplerian Trajectories via Isometric Dual BVH
Romain Abdel-Aal · December 2026
Abstract
Preventing collisional cascades in Low Earth Orbit (the Kessler syndrome [1]) requires screening
active spacecraft ephemerides against hundreds of thousands of tracked debris fragments over
multi-epoch lookahead windows. We present XENO-KESSLER-ORBIT, propagating N
Keplerian 3D debris trajectories across 10 discrete future epochs into R
R
(759.05 ms parallel index build). Querying a target satellite's 10-epoch trajectory through XPv4's
isometric Euclidean bound ( γ
, UB ball,L2 UB ball,L2
) identifies the exact closest simultaneous conjunction (#573526, 4D tube miss-distance 0.0109) while
opening only 0.125% of chunks in 0.44 ms (-fsanitize=address,undefined clean), and simultaneously
returns the local collision-flux log-density ln
Z
β
via O
O
. We note that discrete-epoch R
R
Euclidean distance captures simultaneous epoch conjunctions; resolving sub-step closest approach
between epochs requires either sufficiently fine epoch spacing ∆ t ∆t or piecewise-linear interpolation
across surviving candidate trajectories.

Sub-Millisecond Orbital Conjunction Screening Across 1M Keplerian Trajectories via Isometric Dual BVH
2
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] D. J. Kessler and B. G. Cour-Palais, "Collision Frequency of Artificial Satellites: The Creation of a Debris Belt," Journal
of Geophysical Research: Space Physics, vol. 83, no. A6, pp. 2637–2646, 1978.
