# Roadmap de soumission des papers XENO

*Source: submission-roadmap.pdf (3 pages)*

Roadmap de soumission des papers XENO
1
Roadmap de soumission des papers XENO
5 priorités, échéances 2026–2027, prérequis expérimentaux
Auteur : Romain Abdel-Aal · Établi : décembre 2026
1. Vue d'ensemble
Cinq chantiers, du plus mûr au plus exploratoire : d'abord le cœur théorique XENO (arithmétique BF16
bucket-factored + décodeur tANS GPR + unpacker 3-bit), puis le monstre XPv4 consolidé (dual AABB ∩
ball, extensions algébriques), puis la fusion Schrödinger-Flow + LID, puis le contrôle path-integral MPPI, et
enfin un papier de domaine fort accompagné du dépôt open-source xeno-bench.
#
Papier
Venue visée
Abstract
Papier
Prérequis bloquant
1
XENO (BF16
bucket-factored,
GPR-tANS,
Top7-3Bit)
ICML 2027 (Rio) ou
TMLR
14 janv. 2027
22 janv. 2027
Benchmark
.safetensors
réel (Qwen2.5 /
Llama-3) vs ZipNN
et zstd, gestion
, mesure honnête L3
vs DRAM
2
XPv4 consolidé (P2
+ P13 + P17 + P18 +
P19 + 5 limites
négatives)
VLDB 2027
(Athènes)
25 févr. 2027
1 mars 2027
Vraies têtes
d'un LLM réel
(Llama-3 / Qwen2.5,
, 64K–256K
tokens) sur RULER /
Needle-in-a-Haystac
k
3
Schrödinger-Flow +
LID fusionnés
(Tweedie
 +
dimension
intrinsèque
)
NeurIPS 2027
mai 2027
mai 2027
Évaluation sur vrais
embeddings 64D
(latents VAE
CIFAR-10/CelebA,
DINOv2/CLIP
réduits) vs -NN de
Closed-Form
Diffusion Models et
Levina-Bickel
4
XENO-MPPI
(contrôle
path-integral RK4,
1–6 kHz)
L4DC 2027 LBR
puis CoRL 2027
5 avr. 2027 (LBR)
~24–27 mai 2027
CartPole swing-up
(4D) + Quadrotor
2D/3D (6D) vs
MPPI en ligne
classique
5
Un papier de
domaine +
xeno-bench
Selon option (A/B/C
ci-dessous)
variable
variable
Simulation k-Wave
(A), ou finalisation
(B), ou note
théorique (C)
Figure 1. Quantitative highlights extracted from the reported values (percentages and latencies).
2. Priorité #1 : Paper 1 (XENO)

Roadmap de soumission des papers XENO
2
Le cœur est solide : Bucket-Factored avec
 associatif vérifié, immunité Kulisch, vérification
Freivalds exacte dans
, décodeur tANS 100 % GPR exploitable dans un noyau Linux (_bzhi_u64, table
8 KiB L1), et unpacker 3-bit AVX2 vpshufb + vpmullw sans vpsrlvd. Zéro problème d'antériorité sur ce
cœur.
Où soumettre : ICML 2027 à Rio (abstract 14 janv. 2027, papier 22 janv. 2027), ou TMLR dès le 4 janv.
2027 (flux continu), ou SOSP 2027 / ASPLOS 2028 en avril 2027 si l'angle systèmes est préféré.
Prérequis unique : un benchmark complet sur un vrai .safetensors (Qwen2.5 ou Llama-3) avec gestion du
cas
, face à ZipNN et zstd, et une mesure honnête L3 vs DRAM (plage observée 1.05×–1.27× vs Raw
4-acc FMA).
3. Priorité #2 : Paper 2 consolidé (XPv4)
Fusions : Paper 2 (XPv4) + Paper 13 (Active-Mask pour capteurs/dimensions manquantes) + Paper 17
(identité exacte
 en
) + Paper 18 (
 sur
 avec
 sur
) + Paper 19 (invariance
 +
limite ASPE) + les 5 limites négatives (D=128 SimHash, TriStream, Flat-Attention, 3D
, RIP/QEC/Rule
30).
Où soumettre : VLDB 2027 (round de mars, Athènes ; abstract 25 févr. 2027, papier 1er mars 2027), ou
SIGMOD 2027 Round 2 (abstract 10 avr., papier 17 avr. 2027), ou NeurIPS 2027 (mai 2027) si la version «
apprentissage » est préférée.
Prérequis unique : brancher de vraies têtes
 extraites d'un LLM réel (Llama-3 / Qwen2.5,
,
64K–256K tokens) sur RULER / Needle-in-a-Haystack.
4. Priorité #3 : Paper 3 + Paper 10 fusionnés
Les deux reposent sur le même opérateur : évaluer
 sans approximation sur
 à différentes
échelles , pour auditer la géométrie locale d'un dataset. Cela donne le score de Tweedie
 (transition de
phase de mémorisation), la dimension intrinsèque locale
 et la détection OOD.
Où soumettre : NeurIPS 2027 (mai 2027), ou ICML 2027 (22 janv.) si les expériences sont prêtes plus tôt.
Prérequis unique : évaluer sur de vrais embeddings/latents 64D (latents VAE CIFAR-10/CelebA,
embeddings DINOv2/CLIP réduits à 64D) face au -NN de Closed-Form Diffusion Models (TMLR 2025) et à
Levina-Bickel.
5. Priorité #4 : Paper 4 (XENO-MPPI)
Public contrôle/robotique distinct, avec une astuce mathématique propre (racine
 exacte à
) et
333–6 186 Hz vérifiés.
Où soumettre : prise de date courte à L4DC 2027 Late-Breaking Results (5 avril 2027), papier complet à
CoRL 2027 (~24–27 mai 2027), ou IEEE RA-L en flux continu.
Prérequis unique : validation sur CartPole swing-up (4D) + Quadrotor 2D/3D (6D) face au MPPI en ligne
classique.
6. Priorité #5 : un papier de domaine + xeno-bench
Choisir une seule option :
• Option 5A (Physique / Biomédical, la plus spectaculaire) : XENO-ACOUSTIC (corrigé
,
suppression d'intensité 1 003 044× en 1.64 ms) → IEEE TUFFC ou ICASSP. Prérequis : validation sur
simulation k-Wave transcrânienne.
• Option 5B (Finance quantitative, la plus rapide) : XENO-HESTON-COV (
 exact à
3.02e-13) → ACM ICAIF 2027 ou Journal of Computational Finance.

Roadmap de soumission des papers XENO
3
• Option 5C (Privacy, note théorique courte) : XENO-DP-ORACLE (corrigé + impossibilité d'élagage à
petit ) → TPDP ou workshop Privacy ICML/NeurIPS 2027.
Le reste (papers 5, 7, 8, 9, 11, 14, 15, 16, 20, 21, 23) : regroupé dans le dépôt GitHub xeno-bench + un
Technical Report arXiv, « 15 Scientific & Systems Case Studies with Bounded Dual-Tree Retrieval », citable
dans les 4–5 papiers principaux.
7. Calendrier (dès cette semaine → mai 2027)
• Cette semaine (déc. 2026) : ouvrir/valider le compte OpenReview (avant le 31 déc.) ; exécuter le test
.safetensors réel pour Paper 1.
• Janvier 2027 (4–22 janv.) : soumettre Paper 1 (XENO) à ICML 2027 ou TMLR.
• Février–Avril 2027 : soumettre Paper 2 consolidé (XPv4 + tests Qwen/Llama réels) à VLDB 2027 (1er
mars) ou SIGMOD 2027 R2 (17 avr.) ; L4DC LBR le 5 avr. pour Paper 4.
• Mai 2027 : soumettre Paper 3+10 (Schrödinger-Flow + LID) à NeurIPS 2027, et Paper 4 (XENO-MPPI)
complet à CoRL 2027.
8. Checklist des prérequis expérimentaux
• [ ] Paper 1 : benchmark .safetensors réel (Qwen2.5 / Llama-3), cas
, vs ZipNN et zstd, courbes L3
vs DRAM.
• [ ] Paper 2 : têtes
 réelles,
, 64K–256K tokens, RULER + Needle-in-a-Haystack.
• [ ] Paper 3+10 : latents VAE CIFAR-10/CelebA + DINOv2/CLIP réduits 64D, baselines -NN CFDM et
Levina-Bickel.
• [ ] Paper 4 : CartPole swing-up (4D) + Quadrotor 2D/3D (6D) vs MPPI en ligne.
• [ ] Paper 5 : une option choisie et validée (k-Wave transcrânien, ou Heston finalisé, ou note DP).
• [ ] xeno-bench : dépôt + Technical Report arXiv pour les 11 papers restants.
9. Notes
Les échéances 2027 proviennent du plan de soumission établi en décembre 2026 ; les dates annuelles des
venues sont à reconfirmer sur les sites officiels (OpenReview / CMT) avant chaque vague. Les « prérequis
uniques » correspondent chacun à un benchmark à lancer sur du matériel réel : ce sont eux, et non la rédaction,
qui fixent l'ordre réel des soumissions.
