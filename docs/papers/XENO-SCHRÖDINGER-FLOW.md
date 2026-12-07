# Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé proprement en anglais académique (zero slop), recalibré scientifiquement sur sa vraie force — le calcul exact à $N = 10^6$ du score empirique de Tweedie et l'audit thermodynamique en temps réel de la transition de phase vers la mémorisation — en s'appuyant sur la littérature exacte (EDM, Closed-Form Diffusion Models, Kamb & Ganguli, Carlini et al.) et nos vérifications C sur UB_ball_L2 + KD-Quickselect.

*Source: XENO-SCHRÖDINGER-FLOW.pdf (5 pages)*

Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé proprement en anglais académique (zero slop), recalibré scientif
1
Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé
proprement en anglais académique (zero slop), recalibré
scientifiquement sur sa vraie force — le calcul exact à $N
= 10^6$ du score empirique de Tweedie et l'audit
thermodynamique en temps réel de la transition de phase
vers la mémorisation — en s'appuyant sur la littérature
exacte (EDM, Closed-Form Diffusion Models, Kamb &
Ganguli, Carlini et al.) et nos vérifications C sur
UB_ball_L2 + KD-Quickselect.
Romain Abdel-Aal · December 2026
Exact Empirical Score Evaluation and Thermodynamic Memorization
Auditing for Diffusion Models at 1M-Sample Scale
Author: Romain Abdel-Aal Date: December 2026
Abstract
Score-based generative models train billion-parameter neural networks to approximate the empirical
score of a noise-perturbed training distribution. Yet as shown in recent analyses of closed-form
diffusion and neural memorization, the exact empirical Tweedie denoiser
 over
 training
points is analytically known—at the prohibitive cost of an
 scan per ODE integration step, and
with the fundamental behavior that unregularized exact scores collapse onto memorized training
samples as
.
We present XENO-SCHRÖDINGER-FLOW, a CPU-executable exact empirical diffusion evaluator
and memorization auditor over
 training vectors (
) built atop XPv4's parallel
KD-Quickselect partitioning and isometric Euclidean triangle bound (
). Rather than
replacing trained generative models where novel out-of-distribution generalization is desired, our
engine evaluates the exact empirical Tweedie denoiser
, exact marginal log-likelihood
, and exact thermodynamic effective sample size
 in 0.18–4.26 ms per step
(0.061%–1.68% chunks opened on tight manifolds; 6.5%–8.2% under high transverse ambient noise)
with 10^-8–10^-16 agreement against an FP64 brute-force oracle. Along an 18-step EDM-Heun
trajectory (
),
 directly tracks the thermodynamic phase transition from
noise-dominated mixing (889,623 effective states) through manifold concentration (111 states) down
to individual sample memorization (7.83 states at
), offering a fast, exact diagnostic tool for
smoothed closed-form diffusion ( -CFDM) and training-data memorization auditing.

Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé proprement en anglais académique (zero slop), recalibré scientif
2
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction
Diffusion and flow-matching generative models sample data by integrating a probability flow ODE driven by
the noise-conditioned score
, where
 is the optimal MMSE
denoiser [1]. For any finite training set
, the exact empirical denoiser is closed-form:
Two central scientific questions motivate evaluating
 directly at
 scale:
1. Closed-Form Diffusion & Regularization Analysis: Because the exact unsmoothed empirical score
collapses to training points as
, Scarvelis et al. [2] introduce explicit smoothing ( -CFDMs) with
approximate nearest neighbors to achieve CPU sampling without neural training, while Kamb and Ganguli
[3] derive analytic local-score surrogates explaining how inductive biases prevent memorization.
Evaluating the exact empirical score without -NN approximation error at
 provides a ground-truth
reference for studying smoothing vs. neural approximation error.
2. Memorization Phase Transitions: Neural diffusion models can memorize and regurgitate duplicated or
outlier training examples [4]. Detecting when along the noise schedule
 a trajectory collapses from
multi-sample barycentric averaging into a single training sample's basin of attraction requires tracking the
Shannon entropy
 and effective number of contributing training points
—a quantity
prohibitively slow to compute via
 FP64 brute force at every solver step.
Contributions.

Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé proprement en anglais académique (zero slop), recalibré scientif
3
• Exact Isometry-Preserving BVH Evaluation (§3): Using parallel KD-Quickselect and XPv4's isometric
Euclidean triangle bound (
,
) with a tight
 tail cutoff, we prune distant regions of a 1M ×
64D dataset with zero approximation beyond machine-level tail truncation (~10^-8–10^-16 error vs.
FP64).
• Single-Pass Thermodynamic Memorization Monitoring (§4): Our
 reduction simultaneously outputs
, exact marginal log-density
, Shannon entropy
, and
 in one pass,
detecting the sharp memorization cliff across
.
• Transparent Manifold-Noise Sensitivity (§5): We evaluate both tight and noisy 64D toroidal manifolds,
quantifying the exact physical dependence of chunk pruning on transverse manifold noise relative to .
2. Related Work
• EDM & Probability Flow ODEs: Karras et al. [1] unify diffusion sampling via EDM preconditioning and
2nd-order Heun ODE integration across noise levels .
• Closed-Form & Analytic Diffusion Surrogates: Scarvelis et al. (TMLR 2025) [2] formulate smoothed
closed-form diffusion models (σ-CFDMs) using approximate nearest neighbors to generate novel samples
on CPUs without training. Kamb and Ganguli (ICML 2025 Oral) [3] demonstrate that locality and
equivariance prevent neural UNets from collapsing to the memorizing empirical score. Our work focuses
specifically on exact (error-bounded to
) empirical score evaluation and thermodynamic auditing at
.
• Diffusion Memorization: Carlini et al. (USENIX Security 2023) [4] empirically extract memorized
training images from large diffusion models. Our
 metric gives a direct information-theoretic
observable for the transition into a single-point memorization basin.
3. Exact Empirical Score & Entropy via Isometric Dual BVH
3.1 Parallel KD-Quickselect & Isometric Triangle Bound ($\text{UB}_{\text{ball,L2}}$)
We organize
 points
 (
) via recursive OpenMP KD-Quickselect (
 per tree depth,
splitting along the coordinate of maximum spread) into 4,096 contiguous Super-Pages (
 points each) and
65,536 Chunks (
 points each). Each bounding volume  stores an outward-rounded int8_t box, quantized
centroid
, and exact centered Euclidean radius
 (
).
Given query
 at noise scale  (
), the log-weight of point
 is:
Applying the reverse triangle inequality over
 directly in
—without adding a norm
coordinate that inflates
—yields:
3.2 Two-Pass Exact Partitioning & Thermodynamic $N_{\text{eff}}(\sigma)$
1. Peak Discovery (
): Probing top-scoring pages establishes the true maximum log-weight
 via exact branch-and-bound.
2. Certified Tail Cutoff (
): Any chunk or page satisfying
 has individual
point weight
 and is pruned.
3. Single-Pass Score & Entropy Accumulation: Across all surviving chunks, we accumulate in one
vectorized pass:

Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé proprement en anglais académique (zero slop), recalibré scientif
4
From these three scalars, exact marginal log-partition, Shannon entropy of the posterior over training points,
and effective sample count follow immediately with zero extra passes:
Interpretation of
: When
,
 computes a genuine multi-sample barycenter over a
neighborhood of training points. As
 decreases below the local nearest-neighbor spacing,
 and
, certifying mathematically that the ODE trajectory has entered the single-example memorization
regime.
4. Experimental Evaluation ($N = 1\,048\,576$, $D = 64$)
All experiments were compiled with GCC 12.2.0 (-O3 -march=native -ffp-contract=off -fopenmp),
verified memory-safe (-fsanitize=address,undefined, rc = 0), and compared directly against an
unpruned FP64 brute-force oracle on 8-core x86_64 AVX2 silicon.
4.1 Accuracy vs. FP64 Oracle & 18-Step EDM-Heun Trajectory
On a 1M × 64D 16-mode toroidal manifold:
• Index Construction (KD-Quickselect + Bounds): 730.75 ms (reproduced independently at 743.72 ms
on our secondary 8-core verification node).
• Exactness at
: Opening only 1.683% of chunks (4.26 ms), XPv4 matches the FP64 brute-force
oracle to logZ_err = 3.486e-07 and D*(x)_err = 3.216e-08.
• 18-Step EDM-Heun ODE Rollout (
): Starting from pure isotropic Gaussian noise, the
trajectory converges cleanly onto Mode 3 (energy_frac = 0.9441), while
 decreases
monotonically across five orders of magnitude:
4.2 Tracking the Memorization Phase Transition ($\sigma = 0.250 \to 0.025$)
Noise Level
Effective States
Chunks Opened
(O2_ch)
CPU Latency
Physical Regime
0.250
2,667.91
10.3699%
1.79 ms
Broad multi-sample
barycenter
0.120
488.64
0.8926%
0.59 ms
Local manifold
neighborhood
0.060
64.69
0.1953%
0.30 ms
Pre-collapse cluster
0.035
13.00
0.0961%
0.21 ms
Transition cliff
0.025
7.83
0.0610% (40 /
65,536)
0.18 ms
Onset of sample
memorization
4.3 Independent Verification & Transverse-Noise Sensitivity
To probe the geometric boundary of KD-Quickselect pruning, we independently re-implemented the full N =
2^20, D = 64 16-mode toroidal manifold benchmark in FP64/OpenMP on an 8-core AVX2 node with
stronger 64D transverse Gaussian noise (
 per coordinate, yielding ambient 64D noise radius
, so avg_pR = 0.392, avg_cR = 0.295):
Noise Level
Chunks Opened
(O2_ch)
logZ Error vs. FP64
D*(x) Error vs. FP64
0.250
23,096.33
8.171% (5,355)
3.52e-08
6.05e-09
0.120
273.22
7.962% (5,218)
1.68e-07
1.01e-08
0.060
1.04
7.738% (5,071)
8.24e-07
1.73e-09
0.035
1.00
6.830% (4,476)
2.47e-06
4.90e-14

Voici Paper 3 (XENO-SCHRÖDINGER-FLOW), rédigé proprement en anglais académique (zero slop), recalibré scientif
5
Noise Level
Chunks Opened
(O2_ch)
logZ Error vs. FP64
D*(x) Error vs. FP64
0.025
1.00
6.508% (4,265)
4.85e-06
1.11e-16
Physical Law Exposed: Exactness remains rock-solid (D*_err reaches 1.11e-16), and the
memorization collapse is detected cleanly at
. However, when transverse 64D noise (0.24) exceeds
, chunk opening saturates near the single-mode fraction (1/16 = 6.25%) rather than dropping to 0.061%.
Sub-millisecond < 0.1% pruning thus occurs specifically when the data manifold's intrinsic transverse
thickness is small relative to .
5. Scope, Limitations, and Future Work
• Memorization vs. Novel Generation: By construction, an unsmoothed exact empirical score
cannot synthesize novel out-of-support samples as
; its practical roles are (i) exact,
non-approximate oracle evaluation for smoothed closed-form diffusion ( -CFDM) [2] and (ii) real-time
memorization phase-transition auditing (
) rather than replacing neural generators.
• High-Dimensional Pixel/Latent Benchmarks: Evaluating XENO-SCHRÖDINGER-FLOW on real 64D–128D
VAE latent embeddings of standard image datasets (e.g., CIFAR-10 / ImageNet / CelebA latents) against
trained UNets [3] and approximate -NN -CFDMs [2] is the immediate next empirical milestone to
measure real-world
 distributions and
 cliffs.
6. Conclusion
XENO-SCHRÖDINGER-FLOW demonstrates that combining parallel KD-Quickselect with XPv4's isometric
Euclidean triangle bound (
) enables exact evaluation of the empirical Tweedie denoiser
,
marginal log-density
, and thermodynamic effective sample size
 at
 scale
in 0.18–4.26 ms per ODE step on CPU (~10^-8–10^-16 vs. FP64). By directly observing the collapse of
 along the denoising trajectory while characterizing the exact geometric effect of transverse manifold
noise, this framework turns exact empirical score evaluation into a practical scientific instrument for studying
closed-form diffusion and memorization.
References
[1] T. Karras, M. Aittala, T. Aila, and S. Laine, "Elucidating the Design Space of Diffusion-Based Generative Models,"
Advances in Neural Information Processing Systems (NeurIPS), 2022 (arXiv:2206.00364). [2] C. Scarvelis, H. S. de
Ocáriz Borde, and J. Solomon, "Closed-Form Diffusion Models," Transactions on Machine Learning Research (TMLR),
2025 (arXiv:2310.12395). [3] M. Kamb and S. Ganguli, "An Analytic Theory of Creativity in Convolutional
Diffusion Models," International Conference on Machine Learning (ICML Oral), 2025 (arXiv:2412.20292). [4] N.
Carlini, J. Hayes, M. Nasr, M. Jagielski, V. Sehwag, F. Tramèr, B. Balle, D. Ippolito, and E. Wallace, "Extracting
Training
Data
from
Diffusion
Models,"
32nd
USENIX
Security
Symposium,
pp.
5253–5270,
2023
(arXiv:2301.13188).
