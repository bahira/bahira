# Exact Bound-Pruned Transfer-Tensor Contraction over

*Source: Exact Bound-Pruned Transfer-Tensor Contr.pdf (3 pages)*

Exact Bound-Pruned Transfer-Tensor Contraction over
1
Exact Bound-Pruned Transfer-Tensor Contraction over
Romain Abdel-Aal · December 2026
Weakly-Coupled Modular Spin States Author: Romain Abdel-Aal Date: December 2026
Abstract
For 1D modular chains of L
coupled 16-qubit blocks (
≈
total states) interacting via rank- D b D b
boundary couplings
Φ I
s I
, Ψ I
s I
I
I
bounded by I
Φ I , Ψ I
I
C max
I
,Ψ
max

Exact Bound-Pruned Transfer-Tensor Contraction over
2
, exact partition-function contraction at inverse temperature β β scales quadratically in the per-layer
state count (
per transition). We prove a zero-false-negative thermal window criterion using a valid greedy chain
lower bound L best L best
and exact inter-layer slack ∆ global
I max
E I
L
C max
L best ∆ global
I
maxE I
max
best
: any layer state s I s I
with E I
s I
max
E I
∆ global
β
E I
I
)<maxE I
global
is strictly below m best
β m best
and contributes

Exact Bound-Pruned Transfer-Tensor Contraction over
3
e
per chain. Sorting surviving prefix log-weights in double precision (ValId precision fix avoiding
float-tie misordering) enables exact early-break contraction whenever dp_s[i] + beta * C_max < mx -
32.0. Verified to 1.02e-07 exact logZ agreement against brute force (1,679,616 states, 0.13 ms at -O3),
the full 2^{128}-state contraction at β
retains 3,029–12,327 active states per layer and finishes in 1,110.79 ms (ln Z = 518.912144,
-fsanitize=address,undefined clean). Scope is explicitly restricted to weakly-coupled 1D modular spin
chains at moderate-to-high β β (low temperature), rather than arbitrary high-treewidth or
high-temperature ( β
) 128-qubit graphs. (Note de vérification bibliographique : les métadonnées des références externes —
Charikar STOC 2002 et Jégou, Douze & Schmid IEEE TPAMI 2011 — ont été vérifiées par recherche
web.)
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
