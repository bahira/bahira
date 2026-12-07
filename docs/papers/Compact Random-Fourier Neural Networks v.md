# Compact Random-Fourier Neural Networks via 1M-Candidate Greedy OMP Grafting

*Source: Compact Random-Fourier Neural Networks v.pdf (1 pages)*

Compact Random-Fourier Neural Networks via 1M-Candidate Greedy OMP Grafting
1
Compact Random-Fourier Neural Networks via
1M-Candidate Greedy OMP Grafting
Abstract
Random Kitchen Sinks [1] approximate shift-invariant kernels via random cosine features
, typically requiring hundreds or thousands of random features to achieve high
regression accuracy. Conversely, compressing the network down to a handful of neurons normally
requires iterative backpropagation.
We test XENO-NEURON-GRAFTER, evaluating
 random cosine neurons once over
a 64-point coreset (
 normalized activation fingerprints) indexed in XPv4. For an unseen
analytic target
 (4 active dimensions in
), 12 steps of
greedy XPv4-OMP + exact
 ridge regression construct a 12-neuron network in 245.65 ms with
zero backpropagation—reaching Train MSE = 0.00165 and Test MSE = 0.01907 (
) on 256
unseen test samples (-fsanitize=address,undefined clean). Scope is constrained by pre-fixing the
64-sample evaluation coreset at neuron-index build time.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] A. Rahimi and B. Recht, "Random Features for Large-Scale Kernel Machines," Advances in Neural Information
Processing Systems (NeurIPS), vol. 20, 2007.
