# Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual BVH

*Source: CRISPR.pdf (6 pages)*

Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual B
1
Genome-Scale CRISPR-Cas9 Off-Target Partition
Functions and Single-SNP Allelic Discrimination via
Exact Dual BVH
Romain Abdel-Aal · December 2026
Abstract
Safe therapeutic CRISPR-Cas9 guide design requires quantifying genome-wide off-target cleavage
risk across millions of candidate genomic loci and, in allele-specific editing, discriminating a mutant
oncogene from the healthy wild-type (WT) allele differing by a single nucleotide polymorphism (SNP).
Standard alignment heuristics truncate searches at hard mismatch thresholds ( k ≤
–
), missing cumulative low-affinity thermodynamic binding across large genomes. We present
XENO-GENOME-CRISPR, encoding N
16-nt genomic loci into position-weighted 64D PAM-proximal one-hot vectors whose inner product
equals exact additive hybridization free energy − ∆ G t
I Q , K t I −∆G t
t
I . Using XPv4's exact Gibbs partition operator ( O
O
) at inverse temperature β
, the engine computes the genome-scale off-target partition function Z off
β
∑ t e − β ∆ G t Z off
t
e −β∆G t
and exact on-target occupancy probability P on

Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual B
2
e − β ∆ G on
e − β ∆ G on
Z off
P on
−β∆G on
−β∆G on
off
in 11.02 ms (P_on = 0.8924, 47.01× Mutant/WT selectivity, -fsanitize=address,undefined clean).
Furthermore, applying Dinkelbach fractional optimization to I Q mut , K t I
I Q wt , K t I
c
IQ mut
,K t
wt
,K t
isolates guides that preserve mutant affinity (1.5017) while suppressing WT affinity (1.2878) with zero
index rebuild.

Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual B
3
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Introduction and Motivation
Cas9 endonuclease specificity depends critically on PAM-proximal "seed" base-pairing [1] and
position-dependent mismatch penalties [2]. At genome scale, total off-target sequestration depends not merely
on the single closest off-target locus, but on the thermodynamic ensemble of all partially matching sites—the
partition function Z off
β
∑ t e − β ∆ G t Z off
t
e −β∆G t
. Hard mismatch filters ( k ≤
) discard long tails of weak off-targets, whereas brute-force thermodynamic summation over millions of loci
slows interactive guide optimization—especially when jointly maximizing mutant/wild-type allelic selectivity
for single-SNP therapies.
2. Thermodynamic Encoding & Single-SNP Dinkelbach Selection
PAM-Proximal 64D Additive Energy Encoding: Each 16-nt genomic protospacer t ∈
,
is one-hot encoded (4 bases × × 16 positions = 64 dimensions), weighted by PAM-proximal seed sensitivity w
p
w p
so that for any guide query Q Q , ∆ G t

Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual B
4
Q
− I Q , K t I ∆G t
t
I recovers the additive binding free-energy score [1, 2]. Exact Off-Target Partition Function ( O
O
): With e −
e
dual-bound pruning, XPv4 O
O
evaluates Z off
β
∑ t ≠ t on exp
β I Q , K t I
Z off
t I
on
t
and exact fractional on-target occupancy: P on
β

Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual B
5
e β I Q , K on I e β I Q , K on I
Z off
β
P on
e βIQ,K on
I
off
e βIQ,K on
I
in a single pass over 1,048,576 loci. Single-SNP Allelic Selectivity via Dinkelbach: Given mutant allele target
Q mut Q mut
and healthy wild-type allele Q wt Q wt
differing at one nucleotide, Dinkelbach iterates Q
λ
Q mut − λ Q wt
mut
−λQ wt
over the untouched 1M-locus BVH to maximize I Q mut , K t I I Q wt , K t I
c
IQ wt
,K t
IQ mut
,K t
I
, selecting guides with maximal mutant/WT cleavage contrast without re-indexing the genome.

Genome-Scale CRISPR-Cas9 Off-Target Partition Functions and Single-SNP Allelic Discrimination via Exact Dual B
6
3. Empirical Results (
N
Loci, ASAN/UBSAN rc = 0) Executed on an 8-core x86_64 AVX2 CPU (996.40 ms parallel 1M-locus index
build): Genome-Scale Partition & Occupancy ( β
): Targeting locus #400000 across 1,048,576 background DNA sites yields exact on-target occupancy P_on =
0.8924 and Mutant/WT selectivity 47.01× in 11.02 ms. Single-SNP Dinkelbach Discrimination: Converges
without re-indexing to preserve mutant binding (Aff(Mut) = 1.5017) while penalizing wild-type binding
(Aff(WT) = 1.2878).
4. Scope and Limitations
Additive Position-Weight Model: Exact equivalence ∆ G t
− I Q , K t I ∆G t
t
I holds for additive position-dependent mismatch scoring (the standard linear first-order model underlying
MIT/CFD scores [1, 2]); non-additive epistatic interactions between adjacent mismatches or chromatin
accessibility require post-scoring reranking of the top- K K thermodynamic survivors.
References
[1] P. D. Hsu et al., "DNA targeting specificity of RNA-guided Cas9 nucleases," Nature Biotechnology, vol. 31, no. 9, pp.
827–832, 2013. [2] J. G. Doench et al., "Optimized sgRNA design to maximize activity and minimize off-target effects of
CRISPR-Cas9," Nature Biotechnology, vol. 34, no. 2, pp. 184–191, 2016.
