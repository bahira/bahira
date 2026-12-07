# Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakthroughs from CODEX v10.0 (UB_ball_L2 isometric triangle bound, parallel KD-Quickselect, and $\mathbb{Z}_4$-invariant $SU(4)$ synthesis), while stripping all overclaims (#P-complete, PQC, 4.4 TB Nash, Zero-MCMC LIGO, telepathy), fixing the IEEE-754/Zero-Skip/baseline details, and retaining every controlled negative boundary.

*Source: XPv4.pdf (8 pages)*

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
1
Here is the corrected, upgraded, publication-ready
version of Paper 2 (XPv4), integrating the verified
breakthroughs from CODEX v10.0 (UB_ball_L2
isometric triangle bound, parallel KD-Quickselect, and
$\mathbb{Z}_4$-invariant $SU(4)$ synthesis), while
stripping all overclaims (#P-complete, PQC, 4.4 TB
Nash, Zero-MCMC LIGO, telepathy), fixing the
IEEE-754/Zero-Skip/baseline details, and retaining every
controlled negative boundary.
Romain Abdel-Aal · December 2026
XPv4: Sub-Millisecond Exact 1M-Token Vector Retrieval via Quantized
Dual AABB $\cap$ Ball Pruning, Isometric L2 Bounds, and Parametric
Dinkelbach Lifting
Author: Romain Abdel-Aal Date: December 2026
Abstract
Long-context autoregressive decoding is constrained by key-value (KV) cache memory bandwidth,
motivating hierarchical latent pooling (e.g., Fujitsu PHOTON) and geometric range-search indexing.
However, three foundational obstacles limit current designs: (i) unweighted coarse pooling dilutes
isolated high-salience tokens ("needles") by the pooling factor and contaminates retrieved values; (ii)
purely isotropic ball bounds suffer catastrophic collapse under batched multi-query execution when
orthogonal needles expand bounding radii; and (iii) appending
 as an extra lifted coordinate
for Euclidean or Gaussian kernels distorts bounding-ball radii
 when norms vary.
We present XPv4, a training-free, exact-or-bounded vector retrieval engine scaling to
 vectors (
) on x86_64 AVX2 silicon and Turing GPUs (__dp4a).
XPv4 introduces four tightly coupled mechanisms:
1. Outward-Rounded Quantized Dual Bounds (
): Intersecting a directional signed-interval
Hölder bound with a centroid-quantized Cauchy-Schwarz ball bound over int16_t queries ([-32767,
32767] AVX2; [-16256, 16256] 15-bit __dp4a) and int8_t block envelopes guarded by
(0 violations across 80,000 adversarial tests; int32_t-overflow-free up to
).
2. Isometric Euclidean Triangle Bound (
,
): By bounding
directly in
 using an outward-rounded lower bound on
, a single frozen index serves both
inner-product (
) and exact Euclidean/RBF (
) queries with zero norm-coordinate distortion.
3. L3-Resident Single-Barrier Architecture & KD-Quickselect: Partitioning data into 4,096 320 B
Super-Pages (1.250 MiB at
, wholly resident in 8 MiB L3 cache; 11.6 µs Phase-1 scan on 8 cores)
within one OpenMP parallel region, with optional INT4 Tier-0 compression (82.25–82.75 MiB,
6.19×–6.23× vs. 512 MiB FP32).
4. Zero-Rebuild Algebraic Extensions: Supporting Dinkelbach parametric fractional retrieval (bilinear
selectivity, continuous 3D Tanimoto
ROCS, constrained Sharpe), dual absolute-value
OMP,

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
2
Veronese-Plücker 10D ray queries (0.0 algebraic error),
 Meet-in-the-Middle 32Q QUBO (4.295
× 10^9 states),
-invariant
 circuit synthesis (1.78e-15 phase exactness), and cross-model
query-side orthogonal adjoints (Adjoint Plato's Key).
On clustered 1M-token benchmarks with planted needles, XPv4 achieves 25–35 µs (B=1, D=64,
0.0015% chunks opened, ~750×–1,029× vs. 26.1 ms FP32 scan) and 0.507 ms (B=16, ~75×–80×
over a fair register-reused batched AVX2+FMA FP32 baseline). We also report five controlled
negative boundaries—multi-agent ball collapse, flat-attention degradation, loose-cluster lifted-norm
degradation, D=128 SimHash+Gray sorting (2.47% radius reduction, 100% open), and D=128
energy-subspace truncation (0 argmax agreement)—to establish the exact operational envelope of
geometric pruning.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction
At sequence length
 and head dimension
, exact autoregressive attention streams
 of FP32 KV state per head per decode step (1,024.0 MiB at
). Hierarchical
compression architectures such as Fujitsu PHOTON [1] reduce bandwidth via learned bottom-up/top-down
latent pooling, while recent training-free geometric methods model sparse attention as Axis-Aligned Bounding
Box (AABB) and Ball range searching over fixed-size token groups [2].
Deploying exact geometric retrieval at 1M-token scale exposes five concrete failure modes that we diagnose
and solve:
1. Needle Dilution in Unweighted Pooling: Averaging 16 tokens into a coarse level
 attenuates isolated
needle logits by
 (e.g., 14.7000 -> 1.0273) and contaminates retrieved values (cos_vs_GT =
0.0262).

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
3
2. Multi-Agent Orthogonal Collapse: When
 concurrent queries share an index, isotropic
bounds alone collapse (327,683 chunks unpacked, 20.51 ms), because a needle aligned with query
inflates page radius
 for orthogonal queries
.
3. Quantization 1-ULP Underflow vs. Slack Blowup: Quantizing boxes to int8_t without outward
IEEE-754 slack causes silent -127 clamp underflows and false pruning; conversely, naive double-127×
slack forces 100% chunk unpacking.
4. Lifted-Norm Distortion in Euclidean/RBF Queries: Appending
 as an extra coordinate inflates
 whenever norms vary across a page, collapsing pruning on loose clusters.
5. High-Dimensional Curse at
: Attempting to induce spatial locality on isotropic 128D keys via
20-bit SimHash sorting or top-energy coordinate truncation fails analytically due to unconstrained
 tails.
Contributions.
• We prove outward-rounded quantized dual bounds (
) with int32_t safety up to
and derive an isometric Euclidean triangle bound (
,
) requiring zero norm coordinates (§3).
• We design a single-barrier L3-resident AVX2 (INT8/INT4) kernel (11.6 µs Phase-1 scan; 25–35 µs at
1M tokens, B=1) with True-L0 argmax tracking and evaluate it fairly against both unbatched and
register-reused batched AVX2+FMA FP32 baselines (§4, §6).
• We unify zero-rebuild algebraic liftings over the same frozen BVH: Dinkelbach fractional retrieval, OMP,
Veronese 10D ray queries, Meet-in-the-Middle 32Q QUBO,
-invariant
 synthesis, and query-side
orthogonal adjoints (§5).
• We extend the same frozen index with dimension-selective (Active-Mask) queries and an exact parametric
read-out of
, entropy, and tilted expected values on one traversal (§3.5, §4.2).
• We document five reproducible negative boundaries delineating where exact geometric pruning degrades
(§6.2).
2. Related Work
• Hierarchical & Geometric KV-Cache Retrieval: Fujitsu PHOTON (arXiv:2512.20687) [1] trains a
hierarchical encoder-decoder to compress long sequences. Closer to our training-free setting, Dehghankar
and Asudeh (NeurIPS 2026, arXiv:2605.06763) [2] formulate sparse attention as geometric range
searching over token groups enclosed by Balls and AABBs. XPv4 complements [2] by providing (i)
outward-rounded int16 × int8 quantized dual bounds with explicit IEEE-754 1-ULP guards, (ii) an
isometric
 triangle bound preserving one index for inner-product and L2 kernels, (iii) an L3-resident
320 B single-barrier SIMD implementation reaching 25–35 µs, and (iv) empirical characterization of
multi-agent orthogonal collapse.
• Fractional & Sparse Optimization: Dinkelbach's parametric method [3] solves fractional ratios via
sequences of linear subproblems; Orthogonal Matching Pursuit (OMP) [4] greedily selects
maximum-magnitude dictionary atoms.
• Cross-Model Latent Alignment: Plato's Key (Hazy Research, Nov. 2026) [5] demonstrates that
orthogonal Procrustes alignment plus one global scalar transfers factual lookups across frozen LLM
hidden states (41% median single-hop transfer vs. 55% same-model control across 12 base models, noting
multi-hop reasoning as future work). We combine its Procrustes operator with the adjoint identity on XPv4
keys so only queries are rotated.
3. Dual-Bound Algebra, Quantization Safety, and Isometric L2 Bounds
Given
 keys
 partitioned into 4,096 Super-Pages (
 tokens each) and 65,536 Chunks (
tokens each)—optionally constructed via parallel OpenMP KD-Quickselect (
 per tree level)—XPv4
computes exact argmax
 and Gibbs partition sums
 (
).

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
4
3.1 Theorem 1 — Outward-Rounded Directional Box Bound ($\text{UB}_{\text{box}}$)
For any block
 with IEEE-754 guard
 (the reference kernel's ETA = 1.00001)
and the convention
 for an all-zero block:
Because
 enforces
 strictly, clamping never clips any coordinate (
). Quantizing query
 to int16_t on
 (
 on AVX2;
 for 15-bit
split CUDA Turing
__dp4a) with
 (or
 if
),
, and
, selecting
 if
 else
 (_mm256_blendv_epi8) gives:
int32_t Safety:
, equaling
 (
) and
 (
), strictly
below
 (overflow-free up to
).
3.2 Theorem 2 — Centroid-Quantized Ball Bound ($\text{UB}_{\text{ball}}$)
Let
 be the quantized int8_t centroid of block , and
 be the exact Euclidean
radius centered on
 (absorbing centroid quantization error into
). By Hölder's inequality and
Cauchy-Schwarz:
3.3 Theorem 3 — Dual Anti-Collapse Conjunction ($\text{UB}(B) =
\min(\text{UB}_{\text{box}}(B), \text{UB}_{\text{ball}}(B))$)
Under batched multi-query execution (
),
 alone collapses (327,683 chunks unpacked, 20.51
ms): any outlier needle inflates
 isotropically, admitting orthogonal queries. Conversely,
 rejects
orthogonal needles coordinate-wise, while
 eliminates hypercube corner looseness on smooth blocks
(cutting
strength=6.0 unpacking from
1,890 to
670 chunks). Their intersection preserves
1-chunk-per-query selectivity under batching.
3.4 Theorem 4 — Isometric Euclidean Triangle Bound ($\text{UB}_{\text{ball,L2}}$, $\gamma =
1$)
To support exact Euclidean distance and Gaussian RBF kernels (
) without storing
 as a
-th coordinate that distorts
, observe that:
By the reverse triangle inequality over
,
. Using the
outward-rounded quantized upper bound
 from Theorem 2 (with precomputed
), we
obtain a guaranteed lower bound on centroid distance:
Thus, a single frozen D-dimensional index executes both inner-product (
) and exact Euclidean/Gaussian (
) queries with zero norm-coordinate inflation.
In the reference kernel the
 branch additionally intersects
 with a separation bound: since

with

(precomputed
per
block
as
bmax),
one
has
, and the returned bound is
. Rounding guards of
 (inner

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
5
product) and
 (L2) are added before the final outward scaling by
.
3.5 Dimension-Selective Queries (Active-Mask)
When some sensors or embedding coordinates are missing at query time, the kernel accepts a boolean
active_mask of length
 (consolidating the Active-Mask extension). Inactive coordinates are zeroed before
quantization, so they contribute nothing to
, and the box bound reduces to the active coordinates only.
For
 the kernel bypasses quantization and computes the exact squared distance to the block's quantized
box over the active set
:
so pruning remains exact under masking instead of inflating radii with zero-padded coordinates. The per-token
score uses the same masked squared distance, keeping bound and evaluation consistent.
4. L3-Resident Architecture & Single-Barrier Protocol
4.1 Cache-Aligned 3-Tier Memory Hierarchy ($T = 1\,048\,576$)
Configuration
Tier 2 (4,096
Super-Pages)
Tier 1 (65,536
Chunks)
Tier 0 (1,048,576
Tokens)
Total Footprint (vs.
FP32)
XPv4-D64-i8
320 B/page = 1.250
MiB (L3-resident)
272 B/chunk =
17.000 MiB
128.50 MiB (INT8)
146.75 MiB
(3.49× vs. 512 MiB)
XPv4-D64-i4
320 B/page = 1.250
MiB (L3-resident)
272 B/chunk =
17.000 MiB
64.50 MiB (INT4
nibbles)
82.75 MiB (6.19×;
82.25 MiB shared
scales)
XPv4-D128-i8
576 B/page = 2.250
MiB (L3-resident)
528 B/chunk =
33.000 MiB
264.00 MiB (INT8
+ scales)
299.25 MiB
(3.42× vs. 1,024
MiB)
Parallel index construction on 8 cores takes 732.4 ms (INT8), 668.1 ms (INT4), and 743.7 ms with
KD-Quickselect partitioning.
4.2 Single-Barrier 4-Path Decoding & True-L0 Argmax
Executing Phases 1–3 inside a single #pragma omp parallel block eliminates ~30–40 µs of redundant
OpenMP fork/join overhead:
1. Phase 1 (Parallel L3 Scan): Threads stream contiguous 320 B Super-Pages through L3 cache, evaluate
 via _mm256_cvtepi8_epi16 + _mm256_blendv_epi8 + _mm256_madd_epi16, and maintain
thread-local Top-8 heaps.
2. Phase 2 (#pragma omp single Probe): Merges Top-8 pages, probes active chunks to establish global
peak lower bound
, and sets
.
3. Phase 3 (4-Path Decode):
• Zero-Skip (
): tail contribution
, skipped with zero
DRAM reads.
• L3 / L2 Fallbacks: Jensen mean approximations (
 for
;
 for
).
• Exact L0 Vectorized Core: 4-token AVX2 dot products with degree-6 SIMD fast_exp256_ps
(max_rel_err = 3.38e-8) and True-L0 Global Argmax Tracking (resolving XPv2's diffuse-signal
desync where Phase 2 missed global peak #77470).
Parametric read-out. For
 the same barrier accumulates the Gibbs weights over surviving chunks
(threshold
 with
), yielding
 with
, the tilted
entropy
, and the tilted expectation of the value vectors,
 (EV_out) — i.e. the
exact attention output over the same traversal, with no second pass. When
 the value buffer aliases the
key buffer (v_alias_k), so the read-out costs no extra memory.

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
6
5. Zero-Rebuild Algebraic Extensions
An immutable XPv4 BVH natively supports five broader mathematical operators without rebuilding the
1M-vector index:
1. Dinkelbach Parametric Fractional Retrieval: To maximize
 with
,
Dinkelbach's algorithm [3] iterates linear queries
 until arg stabilizes (1–3
iterations):
• *Bilinear
Selectivity
(On/Off-Target):*

against
untouched

(requiring
).
• *Continuous 3D Tanimoto (XENO-ROCS):* Lifting
 and
gives
,
with
unconditionally
positive
denominator
.
• Constrained Sharpe Ratio:
,
 (
).
2. Dual
Absolute-Value
Sparse
Pursuit
(XENO-OMP):
Evaluates

via

with
Gram-Schmidt
orthogonalization [4].
3. Veronese-Plücker 10D Ray Queries & Meet-in-the-Middle 32Q QUBO:
• Lifting
3D
points

to

and
rays

to

satisfies
identically.
• Splitting
 Ising spins (
; up to
,
 states) indexes
 internal
configurations once (
) and prunes external batches o via UB(o, p) <= E_out[o] - E_best (
 memory).
4.
-Invariant
 Quantum Circuit Synthesis: Representing normalized 2-qubit operators
 (
) in
 (
) makes Hilbert-Schmidt overlap
 exact.
Because
, global phase equivalence over
 reduces exactly to four probes over the
discrete center
, while appending T-gate count on coordinate 32 enables zero-rebuild
Dinkelbach T-count Pareto optimization and Meet-in-the-Middle depth doubling (
).
5. Cross-Model Query Adjoints (Adjoint Plato's Key): Given an orthogonal Procrustes map
 fitted via Jacobi SVD on
 anchor states between frozen models  and  [5],
the adjoint identity
 transforms only query
 (
 FLOPs) while
leaving
's 1M-entry index untouched (0 rebuild). This targets Procrustes-aligned semantic hidden-state
banks, not mismatched post-RoPE attention keys.
6. Empirical Evaluation & Controlled Negative Boundaries
Experiments ran on x86_64 8-core Intel Haswell (AVX2/BMI2/FMA, 8 MiB L3, GCC 12.2.0 -O3
-march=native
-ffp-contract=off
-fopenmp,
2.0
GiB
RAM,
audited
-fsanitize=address,undefined clean), complemented by independent 8-core AVX2 C verification suites
(†) and sm_75 Tesla T4 (CUDA 13.0) runs.
6.1 Core Retrieval & Algebraic Benchmarks ($N = 1\,048\,576$)
Benchmark / Regime
Reference Baseline
XPv4 Measured
Speedup / Pruning
Exactness / Fidelity
Theorems 1–3 Safety
(80K tests,
)†
Unprotected int8
viol_box=0,
viol_ball=0
0 false negatives
Exact up to
 I
LLM D=64, B=1
(Needle #742193,
14.70)
FP32 26.135 ms /
XPv2 0.316 ms
0.025–0.035 ms
(11.6 µs Ph.1†)
747×–1,029×
(12.4× vs v2)
#742193,
cos=0.99999, 1 ck
(0.0015%) I

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
7
Benchmark / Regime
Reference Baseline
XPv4 Measured
Speedup / Pruning
Exactness / Fidelity
LLM D=64, B=16
(INT8)
Unbatched 1,506 ms /
Batched AVX2 ~40
ms†
0.507 ms (31,530
q/s)
~75×–80× vs batched
AVX2
16/16 hits,
cos=0.99998, 16 ck
I
LLM D=64, B=16
(INT4)
512.0 MiB FP32
0.693 ms (82.25
MiB)
6.23× mem reduction
16/16 hits,
cos=0.99460 I
LLM GQA D=128,
B=8
Unbatched 1,722 ms /
Batched 654.6 ms†
5.203 ms (0.916
ms argmax†)
126×–714×
8/8 hits,
cos=0.99998,
∆lnZ=0.0059 I
Tesla T4 (D=64, B=1)
(__dp4a 15-bit)
cuBLAS FP16 (~4.0
ms)
0.908 ms
4.4× vs cuBLAS FP16
1–43 chunks opened I
 (
, 1M ×
64D torus)†
FP64 brute-force
743.7 ms build;
8.51–19.6 ms
6.5%–8.2% ck
(0.061% tight)
logZ_err <=
4.9e-6, D*_err
<= 1.0e-8 I
Dinkelbach ROCS (1M,
tight
)
Brute-force (8.63 ms†
/ 485 ms B=8)
1.010 ms† (2.367
ms B=8)
8.5×†–205.0× (1–2
iters)
Exact (#5000,
rocs=0.99846) I
Dinkelbach Twin-Sel
ectivity / Sharpe
Brute-force 492.6 ms
(B=8)
3.05 ms (B=1†) /
6.30 ms (B=8)
78.2× (B=8)
Exact (100% argmax
match) I
OMP (64×1M, 8-sparse)
Brute-force 249.89
ms
22.105 ms
(37.33% ck)
11.3×
8/8 identical atoms I
Veronese 10D Ray
Identity (10K rays)†
Direct 3D line-point
dist^2
0.0 algebraic error†
66.6× (1M splats,
9.55% ck)
PSNR = 45.19 dB
I
QUBO 32Q (4.295 ×
10^9 states)
Exhaustive
10.99 ms (AVX2) /
41.8–112.8 ms†
0.0017%–0.091%
states eval
Exact
 (biased & SK
glass) I

-Synth &
Dinkelbach-T
Unsorted Clifford+T (1M
× 32D)
1.97 ms (
), 7.22
ms (T-Opt)
1.442% ck (

)
1.78e-15
†; 4->1
T-gate; 1.000 MITM
I
*(† Independently verified in our 8-core C/AVX2 test suite; batched B=16 FP32 dot scan measured here is
18.54 ms, i.e., ~35–45 ms with full softmax.)*
6.2 Controlled Negative Results & Operational Envelope
1. Flat-Attention / No-Needle Collapse: Verified here at N=256K, D=64: without a salient logit peak,
clustered NO needle (
) opens 95.66% of chunks (1.00×, zero speedup) and i.i.d. flat opens
100.00%. Exact pruning requires peak-to-background separation exceeding
.
2. Loose-Cluster Lifted-Norm Sensitivity: Using the
 lifted-norm coordinate
 on loose clusters
(
) stretches
, degrading XENO-ROCS pruning from 0.0488% to 99.34% (0.8× vs.
brute-force)—directly motivating Theorem 4's isometric
 formulation.
3. D=128 SimHash+Gray Reordering (XENO-SORT-D128): On 1M i.i.d. Gaussian keys in
, 20-bit
Rademacher SimHash + Gray-code sorting reduces average page radius by only 2.47% (13.31 ->
12.98), leaving 100% of chunks open due to the
 Euclidean tail of unconstrained dimensions.
4. D=128 Energy-Weighted Subspace Pruning (TriStream-D128): Selecting the top T0 = 32 dimensions
by energy
 captures 67.61% of energy on dense Gaussian keys (
), yet produces 0 argmax
agreement with the full 128D exact scan (
, cos_softmax_weights = 0.0031).
5. Low-Dimensional Singular
 Potentials: On 3D Coulomb
 (1M particles, 14-Gaussian expansion),
98.28% of chunks open (5.96–9.17 ms), losing to direct vectorized 1/sqrt(r^2 + eps^2) (1.75–1.96
ms, 0.2×–0.3×).
7. Threats to Validity and Future Work
• Real-World LLM KV Caches: Production deployment requires evaluating XPv4-D128 on extracted pre-
and post-RoPE
 tensors from real Qwen2.5 / Llama-3 GQA checkpoints across RULER and
LongBench workloads (where attention sinks and temporal locality differ from synthetic Gaussians).
• Cross-Family End-to-End Evaluation: Consistent with Plato's Key (41% median 1-hop swap accuracy
on base models) [5], cross-family adjoint retrieval should be benchmarked on downstream QA/reasoning

Here is the corrected, upgraded, publication-ready version of Paper 2 (XPv4), integrating the verified breakth
8
tasks using aligned hidden-state memory banks.
8. Conclusion
XPv4 demonstrates that outward-rounded quantized dual bounds (
) paired with an isometric
Euclidean triangle bound (
) eliminate hierarchical needle dilution, multi-agent orthogonal ball
collapse, and lifted-norm radius distortion. On 1M-vector workloads, the L3-resident single-barrier AVX2
kernel reaches 25–35 µs (B=1) and 0.507 ms (B=16) while supporting zero-rebuild Dinkelbach fractional
optimization, OMP, 10D ray queries, 32Q Meet-in-the-Middle QUBO,
-invariant
 synthesis, and
query-side orthogonal adjoints—alongside five controlled negative experiments that sharply define its
geometric boundaries.
References
[1] Y. Ichikawa et al., "PHOTON: Hierarchical Autoregressive Modeling for Lightspeed and Memory-Efficient Language
Generation," arXiv:2512.20687, 2025 (ACL 2026). [2] M. Dehghankar and A. Asudeh, "Sparse Attention as a Range
Searching Problem: Towards an Inference-Efficient Index for KV Cache," Advances in Neural Information Processing
Systems (NeurIPS), arXiv:2605.06763, 2026. [3] W. Dinkelbach, "On Nonlinear Fractional Programming," Management
Science, vol. 13, no. 7, pp. 492–498, 1967. [4] Y. C. Pati, R. Rezaiifar, and P. S. Krishnaprasad, "Orthogonal Matching
Pursuit: Recursive Function Approximation with Applications to Wavelet Decomposition," Asilomar Conference on
Signals, Systems and Computers, 1993. [5] V. Cheng, J. Liu, M. Yau, and C. Ré (Hazy Research), "Plato's Key:
Transferring Factual Knowledge Across Frozen LLMs via Orthogonal Procrustes Alignment," Nov. 2026.
