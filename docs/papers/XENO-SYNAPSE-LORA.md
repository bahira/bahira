# Zero-Backpropagation LoRA Weight Synthesis from Noisy Calibration Probes via Isometric Dual BVH

*Source: XENO-SYNAPSE-LORA.pdf (1 pages)*

Zero-Backpropagation LoRA Weight Synthesis from Noisy Calibration Probes via Isometric Dual BVH
1
Zero-Backpropagation LoRA Weight Synthesis from
Noisy Calibration Probes via Isometric Dual BVH
Abstract
Adapting a neural weight matrix
 from a handful of noisy observations ( shots) via
gradient descent from scratch suffers severe underdetermination whenever support probes span only a
low-rank subspace of the input space, leaving orthogonal dimensions unadapted.
We evaluate XENO-SYNAPSE-LORA, indexing
 candidate adapter matrices
strictly by their observable 32D response vectors
 across 8 fixed calibration probes
—with zero oracle access to ground-truth weight matrices. When an unseen target task arrives with
only 8 noisy probe observations (
) spanning an 8D subspace of
, XPv4's isometric O2
expectation (
,
) synthesizes an adapted 4×16 weight matrix
 in 1.45–1.93
ms (7.24% chunks opened, -fsanitize=address,undefined clean). Across 64 unseen 16D test
vectors, synthesized weights achieve Test MSE 0.0442 vs. 0.8643 for 80-step SGD trained on the
same 8 noisy observations (19.6× lower error), demonstrating effective manifold-prior recovery
across unobserved nullspace dimensions when the unseen task lies within the indexed adapter family.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
