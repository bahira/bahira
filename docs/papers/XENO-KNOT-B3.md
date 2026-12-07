# Z

*Source: XENO-KNOT-B3.pdf (2 pages)*

Z
1
Z
-Invariant Fibonacci Anyon ( B
B
) Braid Compiling and Dinkelbach Length Compression over 1M Braids Author: Romain Abdel-Aal Date:
December 2026
Abstract
In topological quantum computation with Fibonacci anyons, braiding three quasiparticles in the braid
group B
B
executes S U
gates governed by golden-ratio F F
• and R R -matrices, requiring long braid words to approximate non-topological gates such as the T T -gate
[1]. We present XENO-KNOT-B3, indexing N
Fibonacci B
B
braids in S U
I R
(669.28 ms index build, -fsanitize=address,undefined clean). Exploiting the exact discrete center Z
I , − I
Z
of S U

Z
2
(det = +1) via two global-phase probes, O
O
synthesis compiles a target T T -gate to fidelity 0.998986 (BraidLen = 24) in 0.84 ms, while
Dinkelbach parametric optimization compresses braid length 6× (24 -> 4 crossings at Fid =
0.945503). Furthermore, conjugacy-invariant power-trace spectra ( Tr
U m
m
m
, 0.39 ms) classify unitary equivalence classes up to basis change—while explicitly distinguishing S U
matrix power traces from full two-sector Kauffman/Markov-trace Jones polynomials of closed links.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
References
[1] N. E. Bonesteel, L. Hormozi, G. Zikos, and S. H. Simon, "Braid Topologies for Quantum Computation," Physical Review
Letters, vol. 95, no. 14, 140503, 2005.
