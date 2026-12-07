# Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs

*Source: Program-Synth.pdf (6 pages)*

Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs
1
Sub-Millisecond Semantic Fingerprinting and Greedy L2
Residual Pursuit over 1M Symbolic ASTs
Romain Abdel-Aal · December 2026
Abstract
Syntax-guided program synthesis (SyGuS) and symbolic regression over large expression libraries
suffer from combinatorial search bottlenecks when matching noisy numerical observations against
millions of candidate abstract syntax trees (ASTs). We present XENO-PROGRAM-SYNTH, which
pre-evaluates N
ASTs on 64 canonical input points to form 64D semantic behavior vectors K t
P t
x
, … , P t
x
∈ R
K t
t
t
indexed by XPv4 ( γ
, UB ball,L2 UB ball,L2
Under 15% additive Gaussian observation noise, exact Euclidean nearest-neighbor lookup ( O

Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs
2
O
, γ
) recovers the exact ground-truth symbolic expression #777123 (1.25tanh(2.5x) + 1.00chirp(3.5x)) in
0.499 ms while opening only 0.9735% of chunks (-fsanitize=address,undefined clean). For
out-of-library additive expressions f ∗
P A
P B f ∗
A
B
, a 2-step greedy L2 residual matching pursuit ( r
Q − K P A
P A
) reduces signal MSE by 195× (0.1244 -> 0.00121 -> 0.000638) in 0.72 ms total—while explicitly
noting that greedy residual pursuit is a heuristic approximation rather than an exhaustive O
N
pair search.
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction and Motivation

Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs
3
In Syntax-Guided Synthesis (SyGuS) [1] and data-driven symbolic law discovery [2], enumerative synthesis
often collapses equivalent syntactic trees via observational equivalence—evaluating candidate expressions on
a fixed set of test inputs to deduplicate identical semantics. Extending observational equivalence to noisy
continuous expressions turns program retrieval into a Euclidean nearest-neighbor problem in R
R
: given noisy measurements y
f ∗
x
I
∗
, the maximum-likelihood expression in a finite library P
P t
t
N −
t
under isotropic Gaussian noise is arg
min
t I y − K t I
argmin t
Iy−K t
I
.
2. Semantic Fingerprinting & Greedy Residual Pursuit

Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs
4
Canonical Semantic Embedding (64D): Offline (985.33 ms build for 1,048,576 ASTs), each candidate AST P
t P t
is evaluated on 64 canonical domain points
x
… x
…x
, producing vector K t ∈ R
K t
∈R
indexed by XPv4 ( γ
, UB ball,L2 UB ball,L2
Exact Noisy 1-Step Recovery ( O
O
): At query time, XPv4 computes arg
min
t I Q − K t I
argmin t
IQ−K t
I
via UB ball,L2 UB ball,L2
, guaranteeing exact MLE library recovery with zero missed candidates regardless of additive noise. 2-Step
Greedy L2 Residual Matching Pursuit: When target Q Q lies outside the 1M library ( f ∗ ≈ P A
P B f ∗ ≈P A

Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs
5
B
), subtracting the Step-1 match r
Q − K P A
P A
and issuing a second XPv4 O
O
query fits an additive residual term P B P B
.
3. Empirical Results (
N
ASTs, ASAN/UBSAN rc = 0) Noisy Symbolic Recovery (15% Gaussian noise): Exact identification of
#777123 (1.25tanh(2.5x) + 1.00chirp(3.5x)), opening 0.9735% of chunks in 0.499 ms. 2-Step Greedy
Residual Pursuit: Initial signal energy 0.1244 drops to Step-1 MSE = 0.00121 and Step-2 MSE = 0.000638
(195× MSE reduction) in 0.72 ms total.
4. Scope and Limitations
Greedy Pursuit vs. Exhaustive
Pair Search: Unlike Meet-in-the-Middle decompositions over bilinearly separable operators, 2-step residual
subtraction ( r
Q − K P A
P A
) is a greedy Matching Pursuit heuristic, not an exhaustive search over all N
N
pairs
P A , P B
A
,P B

Sub-Millisecond Semantic Fingerprinting and Greedy L2 Residual Pursuit over 1M Symbolic ASTs
6
: if P A P A
and P B P B
correlate strongly or partially cancel in R
R
, Step 1 may select a non-optimal first term (explaining why Step 2 reduces residual MSE by ~1.9× rather than
collapsing to 0.0). Unparameterized Library Assumption: K_t indexes expressions with fixed constants; fitting
continuous free parameters (e.g., arbitrary c
tanh
c
x
c
tanh(c
) requires either a dense constant grid in the library or lightweight nonlinear least-squares refinement after
retrieval.
References
[1] R. Alur et al., "Syntax-Guided Synthesis," Formal Methods in Computer-Aided Design (FMCAD), pp. 1–8, 2013. [2] M.
Schmidt and H. Lipson, "Distilling Free-Form Natural Laws from Experimental Data," Science, vol. 324, no. 5923, pp.
81–85, 2009.
