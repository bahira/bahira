# Sub-11 ms Exact Retrieval and Histogram Softmax over 1.074 Billion Residual-Quantized Vectors in 1 GiB RAM

*Source: Sub-11 ms Exact Retrieval and Histogram Softmax over 1.074 Billion Residual-Quantized Vectors in 1 GiB RAM.pdf (2 pages)*

Sub-11 ms Exact Retrieval and Histogram Softmax over 1.074 Billion Residual-Quantized Vectors in 1 GiB RAM
1
Sub-11 ms Exact Retrieval and Histogram Softmax over
1.074 Billion Residual-Quantized Vectors in 1 GiB RAM
Romain Abdel-Aal · December 2026
Abstract
Inverted-file and residual vector quantization (IVF-VQ / PQ) [1] compress billion-scale vector indices
into 1 byte per entry, yet exhaustive scanning of 10^9 codes remains memory-bound and exact Softmax
evaluation requires 10^9 exponential evaluations. We introduce XENO-GIGA-1B, representing N
64D vectors in 1.00 GiB of code storage via 65,536 coarse bucket centroids C
b
R
(16,384 items/bucket), a shared 256-entry residual codebook F
c
R
, and a compact 256-bit presence mask per bucket. By precomputing f dot
Q , F
c
f dot
once per query and scanning active bits via _tzcnt/ctzll over each bucket's 256-bit mask, the engine
computes exact per-bucket maxima over the quantized lattice in O
n bkts
bkts
. For every surviving bucket in O
O
, accumulating a 256-bin byte histogram over 16 KiB reduces 16,384 exp() evaluations to at most 256
weighted terms hist[c] * exp(dE). Verified exact to 1.78e-15 ( m best m best
ln

Sub-11 ms Exact Retrieval and Histogram Softmax over 1.074 Billion Residual-Quantized Vectors in 1 GiB RAM
2
Z lnZ ) against raw O(N) evaluation at 4.19M, the full 1.074B-vector O1+O2 query opens 1 / 65,536
buckets (0.002%) in 10.39 ms on an 8-core CPU (-fsanitize=address,undefined clean). We emphasize
that XENO-GIGA-1B performs exact lookup over a 1-byte quantized IVF-VQ lattice (65,536 × 256 =
16.77M distinct quantized points), not lossless storage of 1B unquantized FP32 vectors.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] H. Jégou, M. Douze, and C. Schmid, "Product Quantization for Nearest Neighbor Search," IEEE Transactions on Pattern
Analysis and Machine Intelligence, vol. 33, no. 1, pp. 117–128, 2011.
