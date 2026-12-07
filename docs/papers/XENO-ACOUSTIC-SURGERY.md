# Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing

*Source: XENO-ACOUSTIC-SURGERY.pdf (14 pages)*

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
1
Zero-Rebuild Acoustic Intensity Nulling via Certified
Ball Lower Bounds and Parametric Dinkelbach Focusing
Romain Abdel-Aal · December 2026
Abstract
In focused ultrasound and phased-array wavefront synthesis through heterogeneous media,
maximizing pressure at a target focus A A frequently produces collateral acoustic intensity at an
adjacent sensitive organ B B . A naive linear ratio formulation using signed real pressure I Q B , K t
I IQ B
,K t
I in the denominator fails physically: making I Q B , K t I
−
IQ B
,K t
merely inverts phase by π π while leaving harmful acoustic intensity I p B I
Ip B
I
largely intact. Moreover, replacing linear denominators with max
, I Q B , K t I
B
,K t
breaks affine Dinkelbach pruning whenever I Q B , K t I
IQ B
,K t
. We resolve both flaws by deriving a certified block lower bound on squared acoustic intensity I p B
t

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
2
I
I I Q B , re , K t I I
I I Q B , im , K t I I
Ip B
B,re
,K t
II
B,im
,K t
II
over any Euclidean ball Ball
µ
^
B , R B
Ball( µ
^
B
,R B
: L B
Q
max
, I I Q , µ
^

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
3
B I I − I Q I
R B
I UB int
B ; λ
UB
Q A , B
− λ
L B
Q B , re
L B
Q B , im
L B
µ
^
B
II−IQI
R B
int
A
B

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
4
B,re
B
B,im
Integrated into Dinkelbach fractional retrieval over a 1,048,576-wavefront 64D library on an 8-core
AVX2 CPU, this exact branch-and-bound bound converges in 3 iterations (1.64 ms, 51 chunks opened
total), matches the unpruned FP64 oracle identically, and reduces true collateral acoustic intensity I
p B I
Ip B
I
from 0.7950 down to 7.926 × 10^-7 (1,003,044× intensity suppression) while maintaining 79.3% of
peak target amplitude (0.7888 vs. 0.9951).
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Problem Diagnosis: Why Signed-Pressure Ratios Fail in Wave Physics
Given a 1,048,576-entry pre-computed phase/wavefront library
K t
t
N −
⊂ R
t
⊂R

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
5
I K t I
IK t
I
), target Green's projection Q A ∈ R
Q A
∈R
, and sensitive-organ complex Green's vectors
Q B , re , Q B , im
∈ R
× R
B,re
,Q B,im
×R
, tissue heating and cavitation scale with acoustic intensity I p B
t
I
I I Q B , re , K t I I
I I Q B , im , K t I I
Ip B

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
6
B,re
,K t
II
B,im
,K t
II
, not signed instantaneous pressure Re
p B
B
. A naive linear Dinkelbach ratio I Q A , K t I I Q B , re , K t I
c
IQ B,re
,K t
IQ A
,K t
I
rewards strongly negative I Q B , re , K t I IQ B,re
,K t
I (phase inversion by
I
I
, e.g., OrganSpill = -0.3144), reducing intensity I p B I
Ip B
I
by only 1.6× (0.399² -> 0.314²). Conversely, clamping the denominator with max

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
7
, I Q B , K t I
c
B
,K t
collapses all negative-pressure wavefronts to a flat denominator c
c
, failing to prefer I p B I ≈
Ip B
over high-amplitude inverted phases.
2. Exact Certified Intensity-Nulling Theorem
We formulate true acoustic dead-zone focusing as maximizing target amplitude over squared collateral
intensity: t ∗
arg
max
t ∈
, N
I Q A , K t I I I Q B , re , K t I I
I I Q B , im , K t I I
c
, c
t ∗

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
8
max
IIQ B,re
,K t
II
B,im
,K t
II
IQ A
,K t
I
,c
Note that the denominator is strictly positive everywhere. At Dinkelbach iteration k k with ratio λ k ≥
λ k
, we must find: max
t ∈
, N
I Q A , K t I − λ k
I I Q B , re , K t I I
I I Q B , im , K t I I
max
A
,K t
I−λ k
B,re

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
9
,K t
II
B,im
,K t
II
Theorem (Certified Quadratic-Penalty Block Upper Bound). For any bounding ball Ball
µ
^
B , R B
Ball( µ
^
B
,R B
containing
K t
t ∈ B
t
t∈B
and any vector Q Q with I Q I
IQI
(or general I Q I
IQI

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
10
I I Q , K t I I
I I Q , µ
^
B I
I Q , K t − µ
^
B I I ≥ max
, I I Q , µ
^
B I I − I Q I
R B
: L B
Q
IIQ,K t
IQ, µ
^
B
t
− µ
^
B
I
(0,IIQ,
µ
^

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
11
B
II−IQI
R B
B
Because L B
Q
≥
L B
is a valid lower bound on I I Q , K t I I IIQ,K t
II for every t ∈ B t∈B , and λ k ≥
λ k
, every t ∈ B t∈B satisfies: I Q A , K t I − λ k
I I Q B , re , K t I I
I I Q B , im , K t I I
≤ UB
Q A , B
− λ k
L B
Q B , re
L B

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
12
Q B , im
IQ A
,K t
I−λ k
B,re
,K t
II
B,im
,K t
II
2 )(Q
A
k
B
B,re
B
B,im
with zero false negatives and zero index rebuild regardless of where target A A and organ B B are placed at
query time. I I
3. Experimental Validation (
N
Wavefronts, 64D) We evaluated the exact certified intensity-nulling bound in C/OpenMP on an 8-core x86_64
AVX2 Linux node over 1,048,576 clustered unit-norm 64D wavefronts (4,096 pages × × 256; 65,536 chunks
× ×
σ

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
13
), with overlapping target/organ projections ( Q B Q B
correlated with Q A Q A
c
c
:
Method (1,048,576 Wavefronts)
Target Amplitude
I p A I Ip A
I
Organ Intensity
I p B I
Ip B
I
Intensity Reduction vs.
O
O
Total Chunks Opened
Runtime / Exactness
Standard
O
O
Focus (#111111) | 0.9951 | 7.9504 × 10^-1 | 1.0× (baseline) | — | High collateral spill |
Naive
Signed-Pressure
(v10.5 ref.)
0.4635
9.885 × 10^-2
(-0.3144)
1.6× (phase flip
only)
—
Fails intensity
nulling
Certified
Dinkelbach-L_B^2
(#333333)
0.7888
7.9263 × 10^-7
1,003,044× I
51 (3 iters total)
1.64 ms, exact match
(#333333 == bf) I
4. Scope and Future Work

Zero-Rebuild Acoustic Intensity Nulling via Certified Ball Lower Bounds and Parametric Dinkelbach Focusing
14
This formulation resolves the physical sign-vs.-intensity flaw of v10.5 completely while guaranteeing zero
false negatives under Dinkelbach's fractional stopping criterion. Extending the library from synthetic
unit-norm 64D Green's bases to measured clinical transcranial CT/ultrasound element-phase matrices (with
multiple simultaneous sensitive organs ∑ m I p B m I
∑ m
Ip B m
I
) is immediate via additive lower-bound terms − λ ∑ m L B
Q B m
−λ∑ m
L B
B m
. (Note de vérification bibliographique : les métadonnées des références de Paper 5 — Nadaraya & Watson
1964[1][2], Plate 1995[3][4], et Pearl & Mackenzie 2018 / Pearl 2009[5][6] — ont été vérifiées par recherche
web.)
