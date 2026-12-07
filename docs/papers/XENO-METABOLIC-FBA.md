# Fractional Yield Optimization and Certified Knockout Pruning over 1M Steady-State Metabolic Flux Modes

*Source: XENO-METABOLIC-FBA.pdf (4 pages)*

Fractional Yield Optimization and Certified Knockout Pruning over 1M Steady-State Metabolic Flux Modes
1
Fractional Yield Optimization and Certified Knockout
Pruning over 1M Steady-State Metabolic Flux Modes
Romain Abdel-Aal · December 2026
Abstract
Flux Balance Analysis (FBA) identifies steady-state metabolic flux distributions v ≥
satisfying S v
[1]. While standard linear objectives (e.g., maximal biomass or single-product yield) are solved
rapidly to global optimality by Linear Programming (LP), maximizing non-linear fractional yields
(such as product synthesis per ATP consumed) or auditing flux ensembles under combinatorial gene
knockouts over millions of sampled steady-state modes requires specialized solvers. We present
XENO-METABOLIC-FBA, indexing N
pre-sampled steady-state flux vectors ( v t ∈ R ≥
v t
∈R
, S v t
Sv t
) in XPv4. Using parametric Dinkelbach retrieval ( Q
λ
Q prod − λ Q ATP
prod
−λQ ATP
), the engine switches from raw product maximization (Prod = 4.786, ATP = 5.007, Ratio = 0.96) to
exact fractional efficiency optimization (Prod = 2.262, ATP = 1.465, Ratio = 1.54, +60% energetic
efficiency) in 0.88 ms with zero index rebuild. Furthermore, because metabolic fluxes are strictly
non-negative ( v t , r ≥
v t,r

Fractional Yield Optimization and Certified Knockout Pruning over 1M Steady-State Metabolic Flux Modes
2
), an in-silico gene knockout setting v r
v r
enables exact block-level pruning whenever a chunk's outward-rounded lower bound satisfies L q
r
L q
—activating compensatory bypass pathways (rxn 4..7 at flux 0.792 after blocking rxn 0..3) in 0.12 ms
(-fsanitize=address,undefined clean).
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Formulation: Non-Negative Box Pruning & Dinkelbach Yield
Given a stoichiometric matrix S S , steady-state flux modes v t ∈ ker
S
∩ R ≥
v t
satisfy non-negativity across all 32 reactions. Indexing
v t
t
N −

Fractional Yield Optimization and Certified Knockout Pruning over 1M Steady-State Metabolic Flux Modes
3
t
in XPv4 supports two exact operations beyond linear single-objective LP [1]: Dinkelbach Bio-Energetic Yield
Ratio: Maximizing v prod v ATP
c
v ATP
v prod
v ATP
c
v ATP
) via linear queries Q
λ
e prod − λ e ATP
prod
−λe ATP
converges in 1–3 iterations without touching the BVH. Exact Knockout Feasibility Pruning ( L q
r
L q
): Under a gene knockout eliminating reactions r ∈ K r∈K
v t , r
v t,r

Fractional Yield Optimization and Certified Knockout Pruning over 1M Steady-State Metabolic Flux Modes
4
), every flux vector inside any bounding box B B with L q
r
L q
violates v r
v r
strictly ( min
t ∈ B v t , r ≥ L q
r
s B
min t∈B
v t,r
≥L q
B
) and is pruned at zero DRAM cost.
2. Empirical Validation & Scope (
N
Flux Modes, 32 Reactions) Dinkelbach Yield (Product / ATP, 0.88 ms): Moves from max-product corner
(Prod = 4.786, ATP = 5.007, Ratio = 0.96) to optimal yield (Prod = 2.262, ATP = 1.465, Ratio = 1.54, +60%
ATP efficiency). Knockout Rewiring (0.12 ms): Blocking rxn 0..3 immediately isolates compensatory flux
along alternative pathway rxn 4..7 (flux = 0.792). Scope: Classical single-objective linear FBA on
genome-scale networks (1,000+ reactions) is best handled directly by Simplex/LP [1]; XPv4 adds value
specifically for querying pre-sampled steady-state/elementary-mode ensembles under non-linear fractional
objectives and instant multi-knockout screening.
References
[1] J. D. Orth, I. Thiele, and B. Ø. Palsson, "What is flux balance analysis?," Nature Biotechnology, vol. 28, no. 3, pp.
245–248, 2010.
