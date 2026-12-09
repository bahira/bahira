# XENO // SPEAR — Codex des papers

> **Ce que c'est.** Un index raisonné des joyaux mathématiques du dossier `docs/papers` :
> l'opérateur commun (XPv4), l'arithmétique XENO « bucket-factored », puis ce que chaque
> paper permet de faire, groupé par domaine.
>
> **Provenance.** Synthèse faite à partir des 37 fichiers `.md` du dossier (déc. 2026), qui
> sont le texte extrait des PDF. Les formules sont parfois amputées par l'extraction :
> le PDF reste la source qui fait foi.
>
> **Exactitude.** Les chiffres cités sont ceux **rapportés par les papers**, mesurés sur
> 8 cœurs x86-64 AVX2 / 2 GiB (sauf mention contraire). Ils ne sont pas re-mesurés ici.
> Chaque entrée dit ce qui est exact, approché, ou non établi.

---

## 0. En une minute

Le dossier ne contient pas 37 idées indépendantes : il contient **un noyau** et **des instanciations**.

- **XPv4** est un branch-and-bound exact qui répond à deux questions sur N entrées sans les matérialiser :
  - **O1** : quel `argmax`/plus proche voisin sous un score `Q·K` ?
  - **O2** : quelle est la fonction de partition `Z`, l'espérance de Gibbs `E[V]`, l'entropie et le nombre
    d'états effectif `N_eff` ?
- Le même moteur se décline algébriquement : bornes boîte, boule L2, somme de Minkowski, norme d'opérateur
  unitaire, masque actif, et optimisation fractionnaire de Dinkelbach.
- **XENO** apporte l'autre moitié : une arithmétique BF16 exacte par buckets d'exposants (donc associative,
  déterministe en parallèle) plus des codecs entropiques qui tiennent en registres entiers.

Autrement dit : **XPv4 = interroger exactement un espace trop grand ; XENO = calculer et stocker exactement
sur des bits IEEE-754**. Presque tous les papers sont une application de l'un des deux.

---

## 1. Le noyau XPv4

### 1.1 Le principe

Un espace d'états `S` énorme mais implicitement structuré (produit ou somme de facteurs). On plonge chaque
région `R ⊆ S` dans une géométrie (boîte, boule, somme de Minkowski…), on calcule une borne supérieure
admissible `U(R) ≥ max_{x∈R} s(x)`, et on élague toute région sous le seuil de la fenêtre thermique.

**Lemme zéro faux négatif :** si `U` est admissible et qu'on élague dès que `U(R) < m_best − Δ_cut`, aucun
état de la fenêtre n'est perdu. La somme est donc **exacte sur la fenêtre certifiée**, pas sur tout l'espace.

### 1.2 Les primitives

| Primitive | Question | Ce que ça donne |
| --- | --- | --- |
| `O1` (argmax/NN) | quel `t` maximise `Q·K_t` ? | recherche exacte, MLE, classification, plus proche voisin |
| `O2` (Gibbs/Softmax) | `Σ e^{βQ·K_t}`, `E[V] = Σ V_t e^{βQ·K_t}/Σ e^{βQ·K_t}` ? | régression kernel, posterior bayésien, `ln Z`, entropie, `N_eff` |
| Bornes duales `UB_box ∩ UB_ball` | borne-t-on mieux qu'une boîte seule ? | élague plus fort en haute dimension |
| Somme de Minkowski | et si la clé est `a+b`, chacun dans un arbre ? | débruitage Tweedie, paires compositionnelles |
| Norme d'opérateur / Frobenius | et si les objets ne commutent pas ? | meet-in-the-middle SU(4), rapprochement de circuits unitaires |
| **Active-Mask AABB-L2** | et s'il manque des dimensions observées ? | marginalisation exacte sans reconstruire l'index |
| **Dinkelbach** | et si l'objectif est un ratio `A/B` ? | sélectivité mut/WT, rendement/ATP, fidélité/longueur, signal/interférence |
| **Borne inférieure certifiée sur `|Q·K|²`** | et si l'objectif est quadratique ? | annulation d'intensité acoustique sans faux négatif |

Détails d'implémentation récurrents : hiérarchie KD-Quickselect `4 096 Super-Pages → 65 536 Chunks`
(16 entrées par chunk), centroïdes et rayons quantifiés, boîtes `int8_t` arrondies **vers l'extérieur**,
et un padding 32 octets `D_pad = (D+31)&~31` pour les dimensions arbitraires.

### 1.3 Pourquoi c'est un joyau

Ce n'est pas « un kd-tree plus rapide » : c'est un cadre où **chaque borne est admissible par construction**,
où l'exactitude est **certifiée sur une fenêtre**, et où le coût suit le nombre d'états actifs, pas `N`.
Les oracles FP64 force brute servent à mesurer l'exactitude sur des tailles traitables, et ASAN/UBSAN
audite l'implémentation. Les papers séparent explicitement trois niveaux : `[O]` vérifié par oracle,
`[X]` exact sous bornes certifiées, `[N]` latence machine-dépendante.

---

## 2. Le noyau XENO : « bucket stuff », arithmétique exacte et codecs

### 2.1 BF16 factorisé par exposants

Un BF16 normal s'écrit exactement

```
x = (-1)^S · (128 + M) · 2^(E-134),      (128+M) entier dans [128, 255]
```

Donc tout produit scalaire se factorise par seau d'exposant `b = E_x + E_y − 268` :

```
x·y = Σ_b 2^b · ( Σ_{b(i,j)=b} n_i · n_j )
```

La somme intérieure est une accumulation **int64 pure, associative et commutative**. Quatre corollaires
vérifiés dans le paper :

1. **Déterminisme parallèle exact `1T == 8T`** : pas de dérive de réduction flottante.
2. **AVX2 entière pure** via `vpmaddwd`, sans unité FMA : les produits tiennent en `int16_t`, les sommes
   pairwise en `int32_t`.
3. **Immunité Kulisch à l'annulation** : `[+1e18, 3.141593, −1e18]` renvoie `3.141593` avec une erreur
   nulle, là où `float32` et même `float64` perdent la valeur.
4. **Freivalds exact sur un corps fini** : multiplication par des puissances de deux inversibles, puis
   évaluation modulo le premier de Mersenne `2^61−1` en `__uint128_t` → vérification matricielle à
   **zéro tolérance flottante**.

> Limite explicite : le masquage d'échelle n'est pas du chiffrement IND-CPA. Il cache les échelles à un
> serveur de calcul non fiable, mais laisse fuiter les classes d'équivalence d'exposants et les fréquences.

### 2.2 Codec d'entropie double régime

| Composant | Idée | Chiffre rapporté |
| --- | --- | --- |
| **v6 GPR-tANS** | tANS 11 bits, 5 voies zéro-gap, table 8 KiB L1, `_bzhi_u64`, **zéro registre FPU/SIMD** | 65.98–66.22 % (borne Shannon 65.38 %), décodage 5.93–6.86 GiB/s |
| **v7** | Top-15 exposants en nibbles 4 bits, décodage `vpshufb` + exceptions CSR | 75.02–75.11 % |
| **Top7-3Bit** | Top-7 en 3 bits, 8 codes dans 24 bits, 4 instructions AVX2 (`vpshufb`, `vpmullw`, `vpsrlw`, `vpand`), sans `vpsrlvd` | 71.94 % (2.12 % exceptions) |
| **Unified-4K** | routeur par tuiles de 4 096 poids qui choisit v6/v7 selon la distribution | dense 73.2 %, Adam 78.3 %, ReLU 43.2 %, mixte 64.90 % |
| **TriStream** | un archive, trois niveaux de précision (4b/4b/4b, proxy FP8) | 75.08 % |
| **vmovntdq** | stores non temporels pour éviter le Read-For-Ownership | 1.72× DRAM (13.72 → 23.61 GB/s) |

### 2.3 Transformées et bijections UB-safe

- **`φ32` modulo `2^32`** : bijection préservant l'ordre des flottants, écrite en arithmétique non signée
  (pas d'UB sur `INT32_MIN` / `-NaN`), vérifiée sur les `2^32` motifs.
- **Wavelets 5/3 entières** : lifting réversible sur les flottants, `memcmp == 0`.
- **Annihilation harmonique** par `1 − z^{-1}` : toute somme d'harmoniques amorties/non amorties est annulée
  (résidu 2.55e-15).
- **Rotation 1 pas pour RoPE** : remplace un AR(2) à deux délais ; exactitude 0-ULP de 38.45 % → 60.30 %
  (float32), jusqu'à 73.09 % avec intermédiaires FP64.
- **Auto-réparation NaN-safe** : le prédicat correct est `!(fabs(x[t] − pred) <= tau)`, pas
  `fabs(...) > tau` (qui laisse passer NaN/Inf) ; 54/54 guéris sans FEC.
- **Bornes de codeur** : terminaison carryless de Subbotin en ≤ 2 décalages, domaine 128 bits pour rANS.

### 2.4 Ce que tu peux faire avec ça

- Compresser des poids BF16, du KV-cache, de la vidéo, de l'ADN, de l'OLAP ou des binaires **sans jamais
  perdre un bit** (`memcmp == 0` avant d'afficher un ratio).
- Faire des réductions parallèles **bit-identiques** quel que soit le nombre de threads.
- Vérifier un produit matriciel exactement (Freivalds), sans epsilon.
- Déployer un décodeur entropique **dans le noyau Linux** (`zram`/`zcomp`) sans `kernel_fpu_begin()`.
- Déballer des codes 3 bits en 4 instructions AVX2 sur du DRAM-bound.
- Compresser un exécutable ou un corpus mixte avec le filtre BCJ : `XENO-2765-C + BCJ mod 2^32` donne
  32.65 % sur un corpus mixte (lzma : 44.39 %) et 30.74 % sur un ELF gcc-12, à 907 MiB/s en encodage et
  2.29 GiB/s en décodage, `memcmp == 0` / SHA-256.

---

## 3. Catalogue des joyaux, par domaine

### 3.1 Fondations exactes et inférence bayésienne

#### XPv4 — Évaluation exacte de fonctions de partition
`XPv4.md` · `XPv4-EXACT-FACTORIZED-EVALUATION.md` (même contenu, doublon)
- **Joyau :** le cadre général : quatre moteurs (chaîne de transfert 1D, graphe complet K3/K4 via BVH multi-arbre, somme de Minkowski pour Tweedie, meet-in-the-middle SU(4)) avec un même lemme d'élagage exact.
- **Chiffres :** espace virtuel jusqu'à `2^320` états en < 718 MiB ; oracle 80 qubits pour valider ; `12.1 YB` virtuel pour K4 en 463 MiB.
- **Ce que tu peux en faire :** calculer `min`, `Z`, `H` et `N_eff` sur des espaces combinatories non matérialisables (matière condensée, sum-product #P, débruitage, synthèse de circuits).
- **Honnêteté :** exact seulement sur la fenêtre thermique ; à haute température la masse dominante sort de la fenêtre. Les facteurs « virtuels » sont des ratios de matérialisation, pas des taux de compression.

#### Arbitrary-Subset Marginalization over 1M
`Arbitrary-Subset Marginalization over 1M.md`
- **Joyau :** trois raffinements : *slack extérieur sign-safe* (évite la sous-estimation de 1 ULP quand `x` est négatif), padding 32 octets pour `D` arbitraire, et **Active-Mask AABB-L2** qui borne strictement sur les coordonnées observées `S`.
- **Ce que tu peux en faire :** conditionner une distribution jointe sur un sous-ensemble dynamique de variables sans reconstruire l'index : capteurs asynchrones, modèles graphiques fortement occultés.
- **Chiffres :** assimilation GPS → GPS+IMU → +LiDAR sur D=24 : RMSE vitesse 0.3906 → 0.0023 → 0.0014 (279×), en 5.25 → 1.00 → 0.53 ms. BayesNet D=48 à 87.5 % masqué : `logZ_err = 1.76e-10` en 4.42 ms. À D=256 et 75 % masqué, l'élagage retombe à 47.165 % de chunks ouverts (198.50 ms) : c'est la frontière pratique.

#### Sub-Millisecond Bayesian Hypocenter Inversion
`Sub-Millisecond Bayesian Hypocenter Inve.md`
- **Joyau :** montrer que **mettre `Q_s = 0` sur les capteurs hors ligne biaise le posterior** (pénalité fantôme `-K_{t,s}²`) ; le masque actif marginalise exactement sur les stations en ligne, sans reconstruction.
- **Ce que tu peux en faire :** localisation sismique temps réel avec incertitude complète, même quand des stations décrochent ; démixage d'un événement parasite par Dinkelbach.
- **Chiffres :** 0.42–1.05 ms, 0.708–6.316 % de chunks, 4.26e-14 vs oracle FP64 ; la sélectivité Dinkelbach fait passer la latitude piratée de −73.2 km à −11.5 km.

#### Zero-MCMC Exoplanet Transmission Retrieval
`Zero-MCMC Exoplanet Transmission Retriev.md`
- **Joyau :** même piège du zéro-padding : masquer 8 bandes JWST saturées pile sur la bande CH₄ à 2.3 µm décale `log[CH4]` et `T_eq`.
- **Ce que tu peux en faire :** retrieval atmosphérique milliseconde au lieu d'heures de nested sampling, en marginalisant proprement les bandes saturées.
- **Chiffres :** biais supprimé (`log[CH4] = −2.20 ± 0.15`, `T_eq = 1245 ± 40 K`), chunks ouverts 14.77 % → 1.16 % (12.7×), 1.26 ms, 4.23e-05 vs oracle FP64.

#### XENO-BLIND-ISOMETRY
`XENO-BLIND-ISOMETRY.md`
- **Joyau :** une rotation orthogonale secrète `R` préserve exactement distances, produits scalaires, centroïdes et rayons : `UB_ball,L2` est invariante (0.00e+00 de décalage), sans que le serveur ait `R`.
- **Ce que tu peux en faire :** déléguer un index vectoriel à un serveur semi-fiable avec une obfuscation de coordonnées à coût nul, en gardant l'élagage.
- **Honnêteté :** ce n'est pas du chiffrement sémantique. La Gram matrix fuit et une inversion style Procrustes est possible si des paires clair/chiffré fuient. `UB_box` (AABB) n'est pas invariante par rotation.

#### XENO-DP-ORACLE
`XENO-DP-ORACLE.md`
- **Joyau :** corriger deux bugs de DP : (i) renvoyer l'espérance déterministe `E_β[V]` au lieu d'un tirage aléatoire casse `ε`-DP avec probabilité 1 ; (ii) un cutoff fixe `m_best − Δ_cut` relaxe la garantie en `δ ≈ N·e^{−Δ_cut}`. Il faut `Δ_cut = ε⁻¹·ln(N/δ)` et un échantillonnage catégorique exact par préfixes de chunks.
- **Ce que tu peux en faire :** implémenter correctement le mécanisme exponentiel de McSherry-Talwar sur un grand catalogue.
- **Honnêteté :** théorème d'impossibilité : à petit `ε` avec utilité bornée, 100 % des chunks doivent rester ouverts. L'élagage n'aide que si la plage d'utilité dépasse largement `Δ_cut`.

#### XENO-SHANNON-RD
`XENO-SHANNON-RD.md`
- **Joyau :** une seule passe Boltzmann donne `D(β)`, le score `S(β)` et le taux conditionnel de Blahut-Arimoto `R(β)`, à la précision machine.
- **Ce que tu peux en faire :** balayer la courbe rate-distortion d'un codebook massif sans table de distorsion `N×N` ni rebalayage des multiplicateurs de Lagrange.
- **Chiffres :** erreur 1.33e-15 (distorsion), 3.55e-15 (débit) ; distorsion 0.30945 (`R=0.01`) → 0.05117 (`R=10.20`) en 4.62 ms sur 1M × 32D.
- **Honnêteté :** `R(β)` n'égale la vraie `R(D)` qu'en espérance, et l'élagage ne paie qu'aux hauts débits (`β` grand).

#### XENO-RICCI-DIMENSION
`XENO-RICCI-DIMENSION.md`
- **Joyau :** deux évaluations de `ln Z` à deux échelles gaussiennes donnent la dimension intrinsèque locale `d(x) = [ln Z(σ₁) − ln Z(σ₂)] / [ln σ₁ − ln σ₂]`, sans index k-NN séparé.
- **Ce que tu peux en faire :** estimation LID, détection OOD par effondrement de densité, audit de variétés d'embeddings.
- **Chiffres :** `d = 1.99, 3.97, 5.97, 7.62` pour des variétés vraies de dimension 2, 4, 6, 8 ; 6.48–7.36 ms/requête ; OOD `ln Z = −173.81` en 3.01 ms.
- **Honnêteté :** il faut `σ` au-dessus de l'espacement local mais sous le rayon de courbure, sinon `d̂` est biaisé vers le haut (11.45 mesuré).

#### XENO-SCHRÖDINGER-FLOW
`XENO-SCHRÖDINGER-FLOW.md`
- **Joyau :** évaluer exactement le débruiteur de Tweedie empirique `D*(x)` sur 1M points, plus `ln Z`, l'entropie de Shannon et `N_eff` en une passe ; `N_eff` suit la transition de phase memorisation d'un modèle de diffusion.
- **Ce que tu peux en faire :** instrument scientifique exact pour la diffusion closed-form (σ-CFDM), audit de mémorisation d'un modèle entraîné, référence sans erreur de k-NN approché.
- **Chiffres :** 0.18–4.26 ms/pas, 0.061–1.68 % de chunks sur variétés serrées (6.5–8.2 % sous bruit transverse), accord FP64 entre 10⁻⁸ et 10⁻¹⁶ ; sur 18 pas EDM-Heun, `N_eff` passe de 889 623 (mélange) à 111 (concentration) puis 7.83 (mémorisation d'un échantillon).
- **Honnêteté :** par construction, le score empirique non lissé ne génère pas de nouveauté hors support quand `σ → 0`. C'est un oracle et un audit, pas un générateur.

#### Repulsive Partition-Function Ascent
`Repulsive Partition-Function Ascent.md`
- **Joyau :** inverser le signe du gradient de Hopfield : au lieu de descendre `E = −β ln Z`, on monte, et on repousse une sonde de **tous** les modes stockés à la fois pour trouver des « trous de Chebyshev » (vides topologiques profonds).
- **Ce que tu peux en faire :** détecter OOD par vide, cartographier les zones non couvertes d'une mémoire, stress-tester une représentation.
- **Chiffres :** distance NN ×7.92 (0.1646 → 1.3039), densité +9.13 → −7.91 en 18 pas. Limite physique documentée : une fois la sonde dans l'espace interstitiel équidistant, l'élagage exact tombe à 96.9 → 100 % de chunks (9.08 → 201.57 ms/pas).

### 3.2 Quantique, spins, topologie

#### Exact 40-Qubit Bounded-Cut Spin-Glass Ground States
`Exact 40-Qubit Bounded-Cut Spin-Glass Gr.md`
- **Joyau :** indexer deux moitiés de 20 qubits en hiérarchie à 4 niveaux, puis élaguer sur une borne duale bilinéaire exacte à l'interface bornée `D_cut`.
- **Ce que tu peux en faire :** état fondamental exact et fonction de partition exacte d'un Ising 40 qubits là où `2^40` états dépassent la RAM.
- **Chiffres :** 99.99128 % des `2^32` paires de chunks élaguées (374 584 évaluées), `−E_min = 28.049337`, `ln Z(4.0) = 113.543826`, en 860.85 ms ; `logZ_err = 1.35e-09` sur une vérification brute de 1.05M états.
- **Honnêteté :** le gain dépend de la sparsité de l'interface. Un verre de spin dense tout-à-tous relâche les bornes.

#### Exact Bound-Pruned Transfer-Tensor Contraction
`Exact Bound-Pruned Transfer-Tensor Contr.md`
- **Joyau :** critère de fenêtre thermique à **zéro faux négatif** pour une chaîne modulaire 1D faiblement couplée, avec tri en double précision des préfixes et early-break exact.
- **Ce que tu peux en faire :** contracter un tenseur de transfert de 128 qubits sans énumérer `2^128` états.
- **Chiffres :** 1.02e-07 d'accord `logZ` avec la force brute sur 1 679 616 états (0.13 ms), contraction complète `ln Z = 518.912144` en 1 110.79 ms, 3 029–12 327 états actifs par couche.
- **Honnêteté :** valable pour des chaînes modulaires faiblement couplées à `β` modéré/élevé, pas pour un graphe arbitraire à grand treewidth ni à haute température.

#### XENO-KNOT-B3
`XENO-KNOT-B3.md`
- **Joyau :** utiliser le centre discret `Z(SL(2,ℂ)) = {−I, I}` de SU(2) (deux sondes de phase globale) pour indexer des tresses de Fibonacci anyons, puis Dinkelbach pour compresser la longueur.
- **Ce que tu peux en faire :** compiler une porte T en tresse de Fibonacci (fidélité 0.998986, longueur 24) en 0.84 ms, compresser de 24 à 4 croisements (fidélité 0.945503), classifier des classes d'équivalence unitaire par traces de puissances.
- **Honnêteté :** les traces de puissances de matrices SU(2) ne sont pas les polynômes de Jones/Kauffman complets d'un lien fermé.

### 3.3 Physique, astronomie, ingénierie

#### XENO-3BODY-CHAOS
`XENO-3BODY-CHAOS.md`
- **Joyau :** pré-intégrer 1M de rencontres symplectiques à 3 corps et répondre à un paramètre d'impact `b_imp` par un noyau isométrique qui rend une statistique locale (probabilité d'éjection, périapse moyen).
- **Ce que tu peux en faire :** un atlas statistique de bassins fractals sans relancer une nouvelle Monte Carlo par requête.
- **Chiffres :** 0.56–0.88 ms, 6.012 % de chunks ; `P(éjection) = 0.908` à `b = −0.80` contre `0.153` à `b = +0.20`.
- **Honnêteté :** noyau gaussien de largeur `β` = probabilité moyennée à l'échelle `~1/√β`, pas la prédiction de l'orbite déterministe d'un système chaotique.

#### XENO-KESSLER-ORBIT
`XENO-KESSLER-ORBIT.md`
- **Joyau :** encoder une trajectoire képélienne sur 10 époques en R^40 (position × temps) et chercher la conjonction simultanée la plus proche exactement.
- **Ce que tu peux en faire :** criblage de débris orbitaux sub-milliseconde sans scanner 1M de trajectoires.
- **Chiffres :** 0.44 ms, 0.125 % de chunks, conjonction #573526 (miss-distance 4D 0.0109) ; renvoie aussi `ln Z` local.

#### XENO-HEAR-THE-DRUM
`XENO-HEAR-THE-DRUM.md`
- **Joyau :** inversion spectrale bayésienne rapide sur des disques étoilés perturbés, avec quantification de l'ambiguïté quasi-isospectrale via `N_eff`, et identification d'une **dégénérescence de jauge rotationnelle** des coordonnées de Fourier.
- **Ce que tu peux en faire :** « entendre la forme du tambour » en pratique : posterior inverse en 1.89 ms, même avec les 6 eigenvalues du haut tronquées et du bruit sur les modes.
- **Chiffres :** 1.89 ms, 13.098 % de chunks.
- **Honnêteté :** sans jauge canonique, la moyenne `O2` écrase les amplitudes (`−0.0891` au lieu de `−0.1311`) : c'est un effet de symétrie, pas d'arithmétique.

#### XENO-FMM-64D
`XENO-FMM-64D.md`
- **Joyau :** calcul du champ moyen local de Kuramoto dans `R^64` par l'arbre KD + borne triangulaire isométrique, au lieu d'un Fast Gauss Transform à octree qui explose exponentiellement en dimension.
- **Ce que tu peux en faire :** suivi de synchronisation de 1M d'oscillateurs couplés par noyau gaussien en haute dimension ; paramètre d'ordre local et phase moyenne en une passe.
- **Chiffres :** 8.74–9.58 ms par requête ; cluster synchronisé `r = 0.9999`, phase 0.750 rad ; cluster incohérent `r = 0.0000` (annulation exacte).

#### Data-Driven Subgrid-Scale LES Turbulence
`Data-Driven Subgrid-Scale LES Turbulence.md`
- **Joyau :** remplacer une fermeture SGS algébrique ou un réseau de neurones par une régression kernel exacte sur une bibliothèque de patches d'eddy pré-simulés.
- **Ce que tu peux en faire :** prédire le tenseur de stress SGS et le backscatter local à coût négligeable dans un solveur LES.
- **Chiffres :** 0.36 ms (~2 778 requêtes/s), 0.84 % d'erreur relative, 0.148 % de chunks ouverts.
- **Honnêteté :** c'est un surrogate empirique paramétré par `β`, pas une fermeture analytique sans hypothèse. Il faut inclure des invariants de régime et valider a posteriori dans un solveur couplé.

### 3.4 Biologie et santé

#### Anchor-Conditioned 3D Protein Loop Inpainting
`Anchor-Conditioned 3D Protein Loop Inpai.md`
- **Joyau :** masquer les 48 coordonnées internes d'une boucle de 16 résidus et conditionner sur les ancres N/C-terminales via Active-Mask : le posterior remplit la boucle sans reconstruire l'index.
- **Ce que tu peux en faire :** modélisation de boucles flexibles là où la densité électronique manque, en 1.63 ms.
- **Chiffres :** 2.708 % de chunks, `Neff = 1862.9`, Anchor-RMSD 0.0039, Loop-Middle-RMSD 0.0086.
- **Honnêteté :** démonstration sur une variété synthétique de 32 résidus. Les boucles PDB réelles ont plusieurs bassins, du packing de chaînes latérales et des contraintes stériques : le paper le dit.

#### CRISPR off-target partition functions
`CRISPR.md`
- **Joyau :** encoder un locus 16-nt en one-hot 64D pondéré PAM-proximal, de sorte que `Q·K_t` **égale** l'énergie d'hybridation additive ; calculer la fonction de partition off-target exacte `Z_off(β)` et l'occupation on-target `P_on` ; puis Dinkelbach pour la sélectivité mutant/WT à un SNP.
- **Ce que tu peux en faire :** concevoir des guides Cas9 qui maximisent l'affinité sur l'allèle muté et minimisent l'ensemble thermodynamique off-target, sans re-indexer le génome.
- **Chiffres :** `P_on = 0.8924`, sélectivité mut/WT 47.01×, 11.02 ms sur 1M de loci ; Dinkelbach préserve Aff(mut) = 1.5017 et pénalise Aff(WT) = 1.2878.
- **Honnêteté :** modèle additif position-dépendant (le premier ordre derrière MIT/CFD). Les interactions épistatiques entre mésappariements adjacents ou la chromatine demandent un re-classement post-hoc.

#### XENO-METABOLIC-FBA
`XENO-METABOLIC-FBA.md`
- **Joyau :** optimisation fractionnaire de Dinkelbach sur des modes de flux stationnaires (rendement produit/ATP) + élagage exact par boîte pour les knockouts, en exploitant la non-négativité `v ≥ 0`.
- **Ce que tu peux en faire :** screening instantané de knockouts et de voies de compensation, sur un ensemble de modes pré-échantillonnés.
- **Chiffres :** rendement 0.96 → 1.54 (+60 % d'efficacité ATP) en 0.88 ms ; knockout de rxn 0..3 → flux compensatoire 0.792 sur rxn 4..7 en 0.12 ms.
- **Honnêteté :** la FBA mono-objectif classique reste mieux servie par un LP Simplex. XPv4 brille pour interroger un ensemble de modes sous objectifs non linéaires.

#### XENO-ACOUSTIC-SURGERY
`XENO-ACOUSTIC-SURGERY.md`
- **Joyau :** le bon objectif en acoustique n'est pas la pression signée mais l'**intensité** `|p|²`. Le paper dérive une borne inférieure certifiée sur `|Q·K|²` sur une boule, puis l'intègre à un Dinkelbach paramétrique.
- **Ce que tu peux en faire :** focaliser une onde sur une cible tout en annulant l'intensité sur un organe sensible adjacent, sans reconstruire l'index quand les positions changent.
- **Chiffres :** 3 itérations, 1.64 ms, 51 chunks, suppression d'intensité 1 003 044× (0.7950 → 7.926e-7) en gardant 79.3 % de l'amplitude pic cible.
- **Honnêteté :** bibliothèque synthétique de bases de Green unitaires 64D ; l'extension à des matrices de phase CT/ultrasons cliniques est immédiate en ajoutant des termes de borne, mais pas encore faite.

### 3.5 Finance et sécurité

#### XENO-HESTON-COV
`XENO-HESTON-COV.md`
- **Joyau :** identité de covariance pour les Greeks : `Δ = β·Cov_β(K_S, V)` sous une Softmax kernel, donc le Delta sort dans la **même passe** que le prix, sans différence finie ni poids de Malliavin.
- **Ce que tu peux en faire :** pricer des options asiatiques et barrières sous Heston et obtenir les sensibilités de couverture par simple requête sur une bibliothèque de trajectoires pré-simulées.
- **Chiffres :** 3.02 ms/quote ; Asian 7.408, Up-and-Out Barrier 3.968 (Delta négatif, physiquement correct), Vanilla 11.532 ; identité covérifiée à 3.02e-13 contre des différences finies.
- **Honnêteté :** strike, barrière, maturité et dynamique Heston fixés à la construction de l'index ; pour varier, il faut indexer des résumés de trajectoires ou une base de payoffs.

#### Spectral Heat-Kernel Forensics (AML)
`Spectral Heat-Kernel Forensics for Detec.md`
- **Joyau :** indexer des signatures NetLSD 64D (traces du noyau de chaleur `Tr e^{−τL}`) et détecter des anneaux de blanchiment cyclique par densité spectrale, sans isomorphisme de sous-graphe explicite.
- **Ce que tu peux en faire :** forensique structurelle zero-shot : `ln Z` et `N_eff` séparent les hubs légitimes des anneaux cycliques, et une requête plus proche voisin retrouve un anneau camouflé.
- **Chiffres :** séparation en 9.55 ms (hub : `ln Z = 12.80`, `N_eff = 627 883` ; anneau : `ln Z = 2.30`, `N_eff = 10`) ; anneau #1048572 identifié en 0.09 ms.
- **Honnêteté :** l'extraction des traces de Laplacien reste un pré-traitement hors-ligne ; la robustesse au camouflage réel doit être testée sur Elliptic/AMLSim.

### 3.6 IA, ML, contrôle, graphique

#### XENO-CAUSAL-RUNG3ANMORE
`XENO-CAUSAL-RUNG3ANMORE.md`
- **Joyau :** trois charges apparemment différentes ramenées aux mêmes deux opérateurs : (i) mémoire kernel non paramétrique de 1M prototypes (Nadaraya-Watson exact), (ii) cleanup symbolique FHRR en `SO(2)^32` avec binding unitaire, (iii) inférence contrefactuelle de Pearl rung-3 amortie sur des mondes SCM pré-simulés.
- **Ce que tu peux en faire :** abduction + action + prédiction en une seule passe sur toutes les interventions ; déduction multi-hop sans crosstalk ; régression kernel à 1M prototypes en 7.98 ms/token.
- **Chiffres :** MSE 0.08966 → 0.00608 (14.75×) ; 16/16 déductions exactes à 3 hops avec 10 % de bruit ; contrefactuel 1.30e-14 d'erreur en 1.14 ms.
- **Honnêteté :** les vecteurs unitaires aléatoires en 64D ouvrent 33.74 % des chunks (peu de structure) ; la propagation de faisceau exige un graphe de relations aval cohérent et creux.

#### XENO-MPPI
`XENO-MPPI.md`
- **Joyau :** *Isometric Advantage Embedding* : ajouter la coordonnée `α·(ΔJ_t + c)` à l'état et interroger avec `(x_now, 0)` transforme « proximité d'état + poids de Boltzmann de l'avantage » en une **pure requête de distance euclidienne au carré**. Le décalage constant s'annule dans la Softmax normalisée.
- **Ce que tu peux en faire :** un contrôleur MPPI exact, sans entraînement, qui tourne à 333–6 186 Hz sur CPU au lieu de quelques milliers de rollouts GPU.
- **Chiffres :** 0.162–2.999 ms/pas, 0.65–3.45 % de chunks, pendule amorti non linéaire stabilisé sur 1M de rollouts RK4.
- **Honnêteté :** valable pour `d` faible à modéré (pendule, cart-pole, attitude 3D). En grande dimension, les échantillons hors-ligne ne couvrent plus l'espace : l'échantillonnage local en ligne reste nécessaire.

#### Compact Random-Fourier Neural Networks
`Compact Random-Fourier Neural Networks v.md`
- **Joyau :** OMP glouton sur 1M de neurones cosinus aléatoires pré-évalués, puis ridge exact : construire un réseau compact **sans backprop**.
- **Ce que tu peux en faire :** distillation/construction de petits réseaux à noyau sur une cible analytique.
- **Chiffres :** 12 neurones en 245.65 ms, Train MSE 0.00165, Test MSE 0.01907.
- **Honnêteté :** le coreset d'évaluation de 64 points est fixé à la construction.

#### Greedy Rank-1 Dictionary Pursuit (CP tensor)
`Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP Factorization over 1M Pre-Indexed Atoms.md`
- **Joyau :** matching pursuit discret sur une bibliothèque de 1M de tenseurs rank-1 4×4×4 pré-indexés, au lieu d'ALS continu.
- **Ce que tu peux en faire :** décomposition CP rapide et interprétable d'un tenseur d'ordre 3.
- **Chiffres :** 93.02 % de l'énergie en 4 pas, 38.44 ms (~4.8 ms par requête BVH).
- **Honnêteté :** approximation par discrétisation de la norme spectrale ; ce n'est pas le problème NP-difficile continu résolu exactement.

#### Program-Synth
`Program-Synth.md`
- **Joyau :** fingerprint sémantique 64D d'ASTs (évaluation sur 64 points canoniques) + recherche L2 exacte, puis poursuite gloutonne du résidu pour les expressions hors bibliothèque.
- **Ce que tu peux en faire :** récupérer l'expression exacte sous bruit gaussien 15 % en 0.499 ms, et décomposer additivement une cible hors bibliothèque.
- **Chiffres :** 0.9735 % de chunks ; MSE 0.1244 → 0.00121 → 0.000638 (195×) en 0.72 ms.
- **Honnêteté :** la poursuite gloutonne à 2 pas n'est pas une recherche exhaustive sur les `N²` paires ; si deux atomes corrèlent, le premier pas peut être sous-optimal. La bibliothèque a des constantes fixes.

#### Zero-Epoch Local Kernel Ridge Regression
`Zero-Epoch Local Kernel Ridge Regression.md`
- **Joyau :** apprendre localement, sans époque globale : extraire la frontière active exacte autour de la requête et résoudre un petit système ridge.
- **Ce que tu peux en faire :** régression et classification non linéaires sans gradient descent.
- **Chiffres :** Test MSE 0.00619 en 7.86 ms/requête (vs 0.04238 pour un MLP Adam à 1 200 pas, 6.9× mieux) ; spirales 64 classes entrelacées : 100 % (64/64) en 6.52 ms contre 90.6 % pour un MLP.
- **Honnêteté :** le prototype plafonne à 256 candidats de frontière ; un top-k tas thread-local garantirait l'exactitude globale.

#### XENO-SYNAPSE-LORA
`XENO-SYNAPSE-LORA.md`
- **Joyau :** synthétiser des poids LoRA à partir de 8 sondes bruitées en indexant des adaptateurs candidats par leur **réponse observable** 32D, sans accès aux vrais poids.
- **Ce que tu peux en faire :** adaptation sans backprop, qui récupère même sur les dimensions orthogonales non observées grâce au prior de variété.
- **Chiffres :** 1.45–1.93 ms, 7.24 % de chunks, Test MSE 0.0442 vs 0.8643 pour 80 pas de SGD (19.6×).
- **Honnêteté :** valable seulement si la tâche inconnue tombe dans la famille d'adaptateurs indexée.

#### XENO-RADIANCE-CAUSTIC
`RADIANCE.md`
- **Joyau :** le rassemblement de radiance sur photons/surfels devient une espérance de noyau gaussien exacte, sans troncature k-NN : donc zéro variance Monte Carlo, avec `ln Z` qui mesure directement la densité locale du caustique.
- **Ce que tu peux en faire :** rendu de référence déterministe ou validation de caustiques réfractives ; estimation de densité continue.
- **Chiffres :** 0.35–1.02 ms/requête, 6.297 % de chunks en moyenne, erreur RGB 6.05e-08 vs oracle FP64 force brute, pic du caustique (2.948, 2.392, 1.963).
- **Honnêteté :** la visibilité primaire (intersection rayon-triangle) reste à faire à part ; en CPU, c'est du rendu hors-ligne, pas du 1080p 60 FPS.

### 3.7 Échelle et systèmes

#### Exact Continuous-Query Retrieval over 100M
`Exact Continuous-Query Retrieval over 100M.md`
- **Joyau :** pour des vecteurs binaires 64 bits indexés par tri radix MSD, intersection de deux bornes exactes : *Bitwise Optimal-Corner* (masques AND/OR, expression bitwise en un coup) et *Weighted Hamming-Ball*. Puis LUT exacte de 8 octets pour la requête continue.
- **Ce que tu peux en faire :** argmax exact et fonction de partition de Gibbs sur 100.66M de signatures SimHash en 768 MiB, avec une requête flottante continue.
- **Chiffres :** 3.108 % de chunks en 41.61 ms, erreur `m_err = 0.00`, `logZ_err = 1.42e-14` vs force brute.
- **Honnêteté :** suppose une variété binaire clusterisée ; des flux 64 bits uniformément aléatoires ne se contractent pas par tri MSD.

#### Sub-11 ms Retrieval over 1.074 Billion Vectors
`Sub-11 ms Exact Retrieval and Histogram Softmax over 1.074 Billion Residual-Quantized Vectors in 1 GiB RAM.md`
- **Joyau :** IVF à 65 536 centroïdes grossiers + codebook résiduel partagé de 256 entrées + masque de présence 256 bits par bucket ; histogramme de 256 bins pour réduire 16 384 `exp()` à ≤ 256 termes pondérés.
- **Ce que tu peux en faire :** argmax exact et Softmax exact sur ~1 milliard de vecteurs quantifiés en 1 GiB de RAM, sans scan mémoire exhaustif.
- **Chiffres :** 10.39 ms, 0.002 % des buckets ouverts, exact à 1.78e-15 (`m_best`, `ln Z`) contre l'évaluation brute `O(N)`.
- **Honnêteté :** c'est une recherche exacte **sur le treillis quantifié 1 octet** (16.77M points distincts), pas un stockage sans perte de 1B vecteurs FP32.

#### XENOTRUEPAPER
`XENOTRUEPAPER.md`
- **Joyau :** le paper fondateur des trois couches XENO : arithmétique BF16 factorisée, codage double régime, bijections UB-safe.
- **Ce que tu peux en faire :** c'est la référence à citer pour tout le « bucket stuff » (voir §2).
- **Honnêteté :** les résultats GPU, les vrais `.safetensors` de production et les benchmarks face à ZipNN restent des « next steps » explicites.

### 3.8 Roadmap

#### submission-roadmap
`submission-roadmap.md`
- **Joyau :** le plan de soumission des 5 chantiers : (1) XENO cœur théorique → ICML 2027/TMLR ; (2) XPv4 consolidé → VLDB/SIGMOD/NeurIPS ; (3) Schrödinger-Flow + LID fusionnés → NeurIPS ; (4) XENO-MPPI → L4DC LBR/CoRL ; (5) un paper de domaine + `xeno-bench`.
- **Ce que tu peux en faire :** savoir quel benchmark réel bloque chaque soumission. Le roadmap est clair : ce sont les prérequis expérimentaux (vrai `.safetensors`, vraies têtes LLM, vrais latents VAE, CartPole/quadrotor, k-Wave…) qui fixent l'ordre, pas la rédaction.
- **Honnêteté :** les échéances 2027 sont à reconfirmer sur les sites des venues.

---

## 4. Recettes : « je veux faire X, j'utilise quoi ? »

| Objectif | Primitive / paper |
| --- | --- |
| Chercher le plus proche voisin exact parmi N sans scanner | XPv4 `O1`, §1 ; `Exact Continuous-Query...`, `Sub-11 ms...` |
| Calculer `Σ e^{βQ·K}`, `E[V]`, `ln Z`, `N_eff` | XPv4 `O2`, §1 |
| Marginaliser des dimensions manquantes/saturées sans rebuild | Active-Mask AABB-L2 ; `Arbitrary-Subset...`, `Hypocenter`, `Exoplanet` |
| Optimiser un **ratio** (rendement, sélectivité, fidélité/longueur) | Dinkelbach ; `CRISPR`, `Metabolic-FBA`, `Acoustic-Surgery`, `Knot-B3` |
| Sommer deux espaces indexés (Tweedie, paires) | Somme de Minkowski ; `XPv4` |
| Synthétiser un circuit unitaire exact | MITM non commutatif + norme d'opérateur ; `XPv4`, `Knot-B3` |
| Détecter OOD / estimer la dimension intrinsèque | `ln Z` double échelle ; `Ricci-Dimension`, `Repulsive...` |
| Auditer la mémorisation d'un modèle de diffusion | `Schrödinger-Flow` |
| Contrôle temps réel sans entraînement | `XENO-MPPI` |
| Pricing/Greeks par requête | Identité de covariance kernel ; `Heston-Cov` |
| Compression BF16 sans perte + GEMV | `XENOTRUEPAPER`, §2 |
| Décodeur entropique en espace noyau (sans FPU) | v6 GPR-tANS, §2.2 |
| Unpacking 3 bits rapide | Top7-3Bit, §2.2 |
| Vérifier un matmul sans tolérance | Bucket-factored + Freivalds modulo `2^61−1`, §2.1 |
| Assainir des flottants UB/NaN | `φ32` non signé, prédicat NaN-safe, §2.3 |
| Design de guide CRISPR allèle-spécifique | `CRISPR` |
| Repliement de boucle protéique | `Anchor-Conditioned...` |
| Localisation sismique avec stations hors ligne | `Hypocenter` |
| Caustiques déterministes | `RADIANCE` |
| Fermeture LES rapide | `Subgrid-Scale LES Turbulence` |
| Recherche vectorielle à l'échelle 10⁸–10⁹ | `100M-BITBUCKET`, `GIGA-1B` |
| Un plan de publication cohérent | `submission-roadmap` |

---

## 5. Les limites qu'il faut garder en tête

1. **Fenêtre, pas univers.** XPv4 est exact sur la fenêtre thermique certifiée ; l'égalité `Z = Z_fenêtre` repose sur une décroissance rapide observée, pas prouvée. À haute température, la valeur rapportée n'est plus le `Z` complet.
2. **Le bruit tue l'élagage.** Une somme de Minkowski exacte sur la cible exacte se dégrade dès qu'un bruit gaussien isotrope est ajouté : des milliards d'états deviennent actifs.
3. **La dimension a une frontière.** D=256 à 75 % masqué retombe à ~47 % de chunks ouverts ; `D=128` SimHash, TriStream et Flat-Attention figurent parmi les limites négatives du roadmap.
4. **Les latences ne voyagent pas.** 8 cœurs AVX2 / 2 GiB, Linux ; les millisecondes dépendent de la machine. Les ratios et les `memcmp` sont plus solides.
5. **Benchmarks partiellement synthétiques.** Protéines, CRISPR, sismique, Heston, turbulence, diffusion : chaque paper nomme ce qui manque pour valider sur données réelles. Ne pas présenter un surrogate comme une vérité de domaine.
6. **Les heuristiques restent des heuristiques.** Poursuite gloutonne (OMP, matching pursuit), Dinkelbach paramétrique, k-NN approché des baselines : ce sont des approximations assumées, pas des optima exacts.
7. **Pas de chiffrement magique.** `Blind-Isometry` et le masquage d'échelle de `Freivalds` sont des obfuscations à coût nul, pas du IND-CPA.
8. **Les « facteurs virtuels » ne sont pas des taux de compression.** `12.1 YB` d'espace virtuel en 463 MiB est un ratio de matérialisation d'identifiants, pas une compression de données réelles ni une simulation universelle.
9. **Le PDF fait foi.** Les `.md` sont des extractions : certaines formules sont perdues ou mal transcrites. Avant de citer une équation, ouvrir le PDF.

---

## 6. Index des fichiers

| Papier | Fichier texte | PDF |
| --- | --- | --- |
| XPv4 (cadre général) | `XPv4.md` | `XPv4.pdf` |
| XPv4 (version exacte) | `XPv4-EXACT-FACTORIZED-EVALUATION.md` | `XPv4-EXACT-FACTORIZED-EVALUATION.pdf` |
| Marginalisation sous-ensemble | `Arbitrary-Subset Marginalization over 1M.md` | idem `.pdf` |
| Hypocentre bayésien | `Sub-Millisecond Bayesian Hypocenter Inve.md` | idem `.pdf` |
| Exoplanètes | `Zero-MCMC Exoplanet Transmission Retriev.md` | idem `.pdf` |
| Isométrie aveugle | `XENO-BLIND-ISOMETRY.md` | idem `.pdf` |
| Oracle DP | `XENO-DP-ORACLE.md` | idem `.pdf` |
| Rate-distortion | `XENO-SHANNON-RD.md` | idem `.pdf` |
| Dimension intrinsèque / OOD | `XENO-RICCI-DIMENSION.md` | idem `.pdf` |
| Schrödinger-Flow | `XENO-SCHRÖDINGER-FLOW.md` | idem `.pdf` |
| Ascension répulsive | `Repulsive Partition-Function Ascent.md` | idem `.pdf` |
| Ising 40 qubits | `Exact 40-Qubit Bounded-Cut Spin-Glass Gr.md` | idem `.pdf` |
| Tenseur de transfert | `Exact Bound-Pruned Transfer-Tensor Contr.md` | idem `.pdf` |
| Nœuds / tresses | `XENO-KNOT-B3.md` | idem `.pdf` |
| 3 corps | `XENO-3BODY-CHAOS.md` | idem `.pdf` |
| Kessler | `XENO-KESSLER-ORBIT.md` | idem `.pdf` |
| Tambour | `XENO-HEAR-THE-DRUM.md` | idem `.pdf` |
| Kuramoto / FMM | `XENO-FMM-64D.md` | idem `.pdf` |
| Turbulence LES | `Data-Driven Subgrid-Scale LES Turbulence.md` | idem `.pdf` |
| Boucle protéique | `Anchor-Conditioned 3D Protein Loop Inpai.md` | idem `.pdf` |
| CRISPR | `CRISPR.md` | `CRISPR.pdf` |
| FBA | `XENO-METABOLIC-FBA.md` | idem `.pdf` |
| Chirurgie acoustique | `XENO-ACOUSTIC-SURGERY.md` | idem `.pdf` |
| Heston | `XENO-HESTON-COV.md` | idem `.pdf` |
| AML spectral | `Spectral Heat-Kernel Forensics for Detec.md` | idem `.pdf` |
| Rung-3 / mémoire / VSA | `XENO-CAUSAL-RUNG3ANMORE.md` | idem `.pdf` |
| MPPI | `XENO-MPPI.md` | idem `.pdf` |
| Random Fourier | `Compact Random-Fourier Neural Networks v.md` | idem `.pdf` |
| CP tensor | `Greedy Rank-1 Dictionary Pursuit for 3D Tensor CP Factorization over 1M Pre-Indexed Atoms.md` | idem `.pdf` |
| Program-Synth | `Program-Synth.md` | idem `.pdf` |
| KRR locale | `Zero-Epoch Local Kernel Ridge Regression.md` | idem `.pdf` |
| LoRA sans backprop | `XENO-SYNAPSE-LORA.md` | idem `.pdf` |
| Radiance / caustiques | `RADIANCE.md` | `RADIANCE.pdf` |
| 100M bipolar | `Exact Continuous-Query Retrieval over 100M.md` | idem `.pdf` |
| 1.074B quantifiés | `Sub-11 ms Exact Retrieval and Histogram Softmax over 1.074 Billion Residual-Quantized Vectors in 1 GiB RAM.md` | idem `.pdf` |
| Codec XENO | `XENOTRUEPAPER.md` | `XENOTRUEPAPER.pdf` |
| Roadmap | `submission-roadmap.md` | `submission-roadmap.pdf` |

*Les versions HTML des mêmes papiers sont dans le même dossier.*
