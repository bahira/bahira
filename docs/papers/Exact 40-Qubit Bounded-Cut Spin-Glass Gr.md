# Exact 40-Qubit Bounded-Cut Spin-Glass Ground States and Partition Functions (

*Source: Exact 40-Qubit Bounded-Cut Spin-Glass Gr.pdf (3 pages)*

Exact 40-Qubit Bounded-Cut Spin-Glass Ground States and Partition Functions (
1
Exact 40-Qubit Bounded-Cut Spin-Glass Ground States
and Partition Functions (
Romain Abdel-Aal · December 2026
States) via 4-Level Kronecker Dual Bounds Author: Romain Abdel-Aal Date: December 2026
Abstract
Enumerating
states of a 40-qubit Ising spin glass exceeds RAM capacity by orders of magnitude. For Hamiltonians
partitioned into two 20-qubit halves ( M
states each) coupled across a bounded interface of D cut
D cut
boundary spins— E
a , b
E A
a
E B
b
Φ A
a
, Ψ B
b
A
B
A
B

Exact 40-Qubit Bounded-Cut Spin-Glass Ground States and Partition Functions (
2
—we introduce XENO-TRILLION-40Q, indexing each half in a 4-level hierarchy (Macro 4096 ->
Super-Page 256 -> Chunk 16) sorted by internal energy and boundary coordinates. Evaluating the
exact bilinear dual bound across any block pair
P A , P B
A
,P B
: E
a , b
E A , max
E B , max
min
UB
P A , P B
,
µ
A , µ
B
µ
A
R B
µ
B
R A
R A R B
A,max
B,max
A
,P B
µ

Exact 40-Qubit Bounded-Cut Spin-Glass Ground States and Partition Functions (
3
A
, µ
B
µ
A
R B
µ
B
R A
A
R B
prunes 99.99128% of the 4,294,967,296 chunk-pairs—evaluating only 374,584 pairs to resolve both
exact ground-state energy (-E_min = 28.049337) and exact partition function (ln Z(4.0) = 113.543826,
Ω eff
Ω eff
) over all
coupled states in 860.85 ms on 8 CPU cores (E_min_err = 0.00, logZ_err = 1.35e-09 on 1.05M-state
brute-force verification, -fsanitize=address,undefined clean). This scaling relies explicitly on
bounded-cut sparsity ( D cut
D cut
); dense all-to-all 40-qubit spin glasses loosen cross-coupling ball bounds.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
