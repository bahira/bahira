# Anchor-Conditioned 3D Protein Loop Inpainting in 1.63 ms Across 1M Backbone Conformations

*Source: Anchor-Conditioned 3D Protein Loop Inpai.pdf (2 pages)*

Anchor-Conditioned 3D Protein Loop Inpainting in 1.63 ms Across 1M Backbone Conformations
1
Anchor-Conditioned 3D Protein Loop Inpainting in 1.63
ms Across 1M Backbone Conformations
Romain Abdel-Aal · December 2026
Abstract
In protein structure determination and modeling, flexible surface loops frequently lack clear electron
density while flanking N- and C-terminal anchor residues remain well-resolved. Database loop
modeling methods such as FREAD [1] search structural fragment libraries using anchor geometry,
whereas robotics-inspired ab initio methods such as Kinematic Closure (KIC) [2] sample backbone
torsions subject to exact loop-closure constraints. We apply XPv4's Active-Mask AABB-L2
marginalization (D = 96, D_pad = 128) to anchor-conditioned 3D loop inpainting over N
32-residue 3D loop conformations. Masking out all 48 internal coordinates of the 16 missing central
residues (coords 24..71) and conditioning strictly on the flanking 16 N/C-terminal anchor residues
(coords 0..23 and 72..95), O2 posterior expectation retrieves coherent loop ensembles (Neff = 1,862.9)
in 1.63 ms while opening only 2.708% of chunks—achieving Anchor-RMSD = 0.0039 and
Loop-Middle-RMSD = 0.0086 on a synthetic 32-residue loop manifold (-fsanitize=address,undefined
clean).
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
1. Formulation & Structural Biology Scope
Representing a 32-residue C_\alpha backbone loop in aligned anchor coordinates as a 96D vector K t
R
K t
(32 × 3 coordinates), masking indices [24..71] via xpv4_query_masked restricts the Euclidean Boltzmann
kernel strictly to terminal anchor geometry (
observed coordinates), returning the conditional mean backbone E β
K t I K anchors
E β

Anchor-Conditioned 3D Protein Loop Inpainting in 1.63 ms Across 1M Backbone Conformations
2
t
IK anchors
and conformational diversity N eff
e S N eff
S
in one parallel pass (2.708% chunks, 1.63 ms). Scope & Future Validation: While our synthetic benchmark
validates exact anchor-conditioned sub-2 ms retrieval (Loop-Middle-RMSD = 0.0086), real 16-residue PDB
loops exhibit multiple discrete conformational basins [1, 2], sequence-dependent side-chain packing, and hard
steric constraints. Extending the pipeline to real non-redundant PDB loop databases (filtering by sequence
similarity as in FREAD [1] and post-filtering survivors for steric clashes or KIC closure [2]) is the natural next
step.
References
[1] Y. Choi and C. M. Deane, "FREAD revisited: Accurate loop structure prediction using a database search algorithm,"
Proteins, vol. 78, no. 6, pp. 1431–1440, 2010. [2] D. J. Mandell, E. A. Coutsias, and T. Kortemme, "Sub-angstrom
accuracy in protein loop reconstruction by robotics-inspired conformational sampling," Nature Methods, vol. 6, no. 8, pp.
551–552, 2009.
