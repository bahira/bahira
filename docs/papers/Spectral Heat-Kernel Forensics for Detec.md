# Spectral Heat-Kernel Forensics for Detecting Cyclic Money-Laundering Rings Across 1M Transaction Subgraphs

*Source: Spectral Heat-Kernel Forensics for Detec.pdf (5 pages)*

Spectral Heat-Kernel Forensics for Detecting Cyclic Money-Laundering Rings Across 1M Transaction Subgraphs
1
Spectral Heat-Kernel Forensics for Detecting Cyclic
Money-Laundering Rings Across 1M Transaction
Subgraphs
Romain Abdel-Aal · December 2026
Abstract
Anti-money laundering (AML) systems frequently attempt to detect circular wash-trading and smurfing
rings via explicit subgraph isomorphism queries, which scale poorly across millions of local
transaction neighborhoods. Conversely, NetLSD [1] maps each graph to a compact 64D spectral
heat-kernel trace h
τ
Tr
e − τ L
−τL
capturing structural motifs independent of node labeling. We present XENO-AML-GRAPH, indexing N
64D NetLSD spectral signatures via XPv4 ( γ
, UB ball,L2 UB ball,L2
) for zero-shot structural density forensics. Because cyclic wash-trading rings share characteristic
periodic Laplacian eigenvalue oscillations distinct from broad legitimate hub topologies, a single O
O
kernel density query ( σ
) separates legitimate background hubs ( ln
Z
, N eff
N eff

Spectral Heat-Kernel Forensics for Detecting Cyclic Money-Laundering Rings Across 1M Transaction Subgraphs
2
) from 10 injected cyclic laundering rings ( ln
Z
, N eff
N eff
exact) in 9.55 ms, while O
O
nearest-neighbor
matching
identifies
camouflaged
ring
#1048572
in
0.09
ms
(-fsanitize=address,undefined clean).
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Spectral Heat-Kernel Indexing & Density Isolation
(Terminological note: we evaluate standard graph Laplacians L L , so we name the architecture
XENO-AML-GRAPH rather than hypergraph unless a hypergraph Laplacian is substituted.) Given a
transaction ego-network or k k -hop subgraph G t G t
t ∈
,
) with normalized Laplacian L t L t
, its NetLSD spectral signature [1] samples the heat-kernel trace across 64 log-spaced diffusion scales τ

Spectral Heat-Kernel Forensics for Detecting Cyclic Money-Laundering Rings Across 1M Transaction Subgraphs
3
… τ
τ
…τ
: K t
d
Tr
e − τ d L t
∑ i e − τ d λ i
L t
, d
…
K t
−τ d
L t
i ∑
e −τ d
λ i
t
Indexing
K t

Spectral Heat-Kernel Forensics for Detecting Cyclic Money-Laundering Rings Across 1M Transaction Subgraphs
4
t
N −
t
inside XPv4 (1,076.69 ms BVH build once spectral traces are extracted) turns structural motif lookup and
anomaly clustering into sub-10 ms O
O
and O
O
queries: Zero-Shot Structural Isolation ( O
O
, γ
): Evaluating ln
Z
σ , Q
and N eff
e S
σ
N eff
measures how many graphs in the 1M-graph database share Q Q 's spectral motif within radius ∼ σ ∼σ .
Camouflage Lookup ( O
O

Spectral Heat-Kernel Forensics for Detecting Cyclic Money-Laundering Rings Across 1M Transaction Subgraphs
5
, γ
): Given a suspect circular template Q ring Q ring
, exact nearest-neighbor search pinpoints the closest anomalous transaction subgraph.
2. Empirical Results & Operational Scope (
N
Graphs, 64D) On 1,048,576 64D NetLSD subgraph signatures (10 cyclic wash-trading rings injected at indices
N-10..N-1 amid background hub graphs, ASAN/UBSAN rc = 0): Zero-Shot Density Separation ( σ
Legitimate hub query: ln Z = 12.80, N_eff = 627,883.1 (high structural multiplicity). Cyclic laundering query:
ln Z = 2.30, N_eff = 10.0 (isolating the exact 10 injected rings). Camouflaged Ring Retrieval ( O
O
): Identifies exact injected ring #1048572 in 0.09 ms. Scope & Prerequisites: XENO-AML-GRAPH
accelerates retrieval and density estimation over pre-computed spectral traces; extracting exact or
Chebyshev-approximated Laplacian traces Tr
e − τ L
−τL
across 1M dynamic subgraphs remains an offline/streaming preprocessing step, and robustness against heavy
legitimate-edge camouflage must be benchmarked on labeled real-world AML datasets (e.g., Elliptic /
AMLSim).
References
[1] A. Tsitsulin, D. Mottin, P. Karras, A. Bronstein, and E. Müller, "NetLSD: Hearing the Shape of a Graph," Proc. 24th ACM
SIGKDD International Conference on Knowledge Discovery & Data Mining (KDD), pp. 2347–2356, 2018.
