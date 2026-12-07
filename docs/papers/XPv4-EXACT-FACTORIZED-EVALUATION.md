# Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables

*Source: XPv4-EXACT-FACTORIZED-EVALUATION.pdf (6 pages)*

Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables
1
Évaluation exacte de fonctions de partition sur des
espaces d'états non matérialisables
Abdel-Aal Romain · 7 décembre 2026
Abdel-Aal Romain · 7 décembre 2026
Un cadre de branch-and-bound vérifié contre des oracles force brute
Abstract (résumé)
De nombreux objets combinatoires sont trop grands pour être énumérés (
 états), mais admettent
une description implicite comme produit ou somme structurée de petits facteurs. Nous décrivons XPv4,
un cadre de branch-and-bound (BB) qui calcule le minimum, la fonction de partition, l'entropie et la
dégénérescence effective d'un score sur un tel espace sans jamais le matérialiser. Le cadre est
instancié sur quatre domaines algébriques : (i) la contraction d'un tenseur de transfert le long d'une
chaîne modulaire 1D ; (ii) des modèles de spins sur graphe complet K3/K4 via un BVH multi-arbre ;
(iii) les sommes de Minkowski de deux BVH pour le débruitage de Tweedie d'un modèle de diffusion
compositionnel ; (iv) un meet-in-the-middle non commutatif pour la synthèse de circuits SU(4) à
invariance de phase
Z_4.
Aux plus grandes tailles, l'espace virtuel atteint
 états alors que la mémoire résidente
de pointe reste sous 718 MiB sur un nœud de 2 GiB. La justesse de chaque moteur est contrôlée contre
un oracle FP64 force brute à taille traitable ; nous séparons explicitement ce qui est vérifié par oracle,
ce qui est exact conditionnellement à des bornes certifiées, et ce qui reste une limite documentée.

Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables
2
Figure 1. Implicit state space, materialization factor, resident memory and oracle error for the six engines. All quantities are
recomputed from the raw counts; the 160Q oracle bar is a floor for a reported zero.
1. Cadre et conventions
Soit  un ensemble fini, spécifié implicitement, et
 un score réel (pour un Hamiltonien de spin,
). Pour
 on pose
La convention de signe est fixée par ces identités :
 est l'entropie de Gibbs, et non l'entropie
thermodynamique d'une énergie. En notant
 l'énergie, elle s'écrit
, la forme physique
usuelle ; c'est la même quantité, et les valeurs rapportées la vérifient (à
 pour 320Q :
,
,
). La notation mixant  et
 dans le document source est une coquille ; le calcul,
lui, est cohérent.
Fenêtre thermique. Pour un paramètre de troncature  (
 pour la sommation,
 en pré-filtrage), on
pose
 et
Toute contribution hors de
 est pondérée par au plus
.
Bornes admissibles. Pour une région
, une borne supérieure admissible est
U(R) _x R s(x).
Lemme (zéro faux négatif). Si
 est admissible et si l'on élague  dès que
, alors aucun
 n'est élagué. Preuve. Si
, alors
, contradiction.
Ce lemme garantit que la somme calculée est exacte sur la fenêtre
. Il ne borne pas la masse hors fenêtre,
majorée par
 : cette borne n'est pas uniformément petite en
. La troncature à
 n'est donc
précise que si le nombre d'états exclus reste très inférieur à
 (à
), ou si la queue décroît
rapidement. À basse et moyenne température (
 sur les instances ci-dessous) c'est le cas, et l'oracle
à 80 qubits le confirme à
 près. À haute température (
, régime entropique sur
 états), la fenêtre
ne peut plus contenir la masse dominante de  : la valeur rapportée y est celle de
, pas de  complet. C'est
la principale réserve de justesse du travail.
2. Bornes utilisées
Chaque borne est admissible par construction, seule hypothèse du lemme.
Boîte (box). Pour un plongement dans une boîte
, le maximum d'une forme bilinéaire sur la boîte est
majoré par arithmétique d'intervalles, ou par la borne duale exacte, sur chaque arête d'un graphe, avec
centroïdes  et rayons  :
Elle se re-dérive par Cauchy-Schwarz avec
,
.

Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables
3
Boule L2 et somme de Minkowski. Pour
 (somme de Minkowski) :
intersectée avec la boîte de Minkowski
. C'est l'inégalité triangulaire inverse ; elle étend les
bornes boule/boîte à la somme de deux arbres.
Norme d'opérateur unitaire. Pour des matrices unitaires
, on a
 et
, d'où, avec
 :
borne de Frobenius admissible pour le rapprochement non commutatif
, invariante sous le centre
de phase
 (le centre de SU(4)).
3. Quatre instanciations
Toutes partagent la même boucle : plonger, borner, élaguer selon le lemme, puis sommer exactement les états
retenus. Elles diffèrent par l'algèbre de  et par l'oracle.
3.1 Chaîne 1D et tenseur de transfert (UNIVERSE-320Q)
 est une chaîne modulaire de
 blocs de 20 qubits (
 états par bloc), couplages frontière de
rang
. La procédure : (1) borne inférieure gloutonne valide
 ; (2) slack inter-couches exact
qui certifie qu'aucun état ne bat
 ; (3) filtrage thermique zéro-faux-négatif à
 ; (4) contraction de
tenseur de transfert triée en FP64 avec coupure exacte (early-break) et propagation exacte de
. Sorties
simultanées :
,
,
,
.
Pourquoi cela reste non trivial malgré
 : même si l'interaction est de rang 4, le facteur de Boltzmann
 est non linéaire, donc de rang plein (
) ; une matrice de transfert naïve coûterait
opérations, réduites à
–
 par le tri et l'early-break en régime froid.
Oracle (16 × 5Q = 80 qubits,
 états, DP non élaguée) : à
, écart sur
 de
, sur
 de
 ; à
, écart sur
 de
. La chaîne 160Q reproduit un écart nul à
.
Réel (
, génération 3211.7 ms, ~604 MiB) :
contraction
12
3909.486043
7.9021
2 703.07
0.8 ms (25 760 ops)
8
2609.589363
11.7721
129 590.32
3.6 ms (202 038 ops)
5
1636.849952
19.5961
323 938 377.32
232.7 ms (4 247 452 ops)
Le nombre d'opérations de contraction (
–
) est minuscule devant
 : c'est la mesure directe de
l'élagage. La justesse repose sur l'exactitude de la représentation de rang
 ; l'oracle à 80 qubits valide le
pipeline de bout en bout, mais pas
 sur toute la longueur
 (il porte sur une chaîne plus courte).
Voir section 7.
3.2 Graphe complet K4 / K3 (YOTTABYTE-80Q-K4)
 = 4 blocs de 20 qubits tous-avec-tous (K4, 6 interfaces de rang 6, treewidth 3). Une matrice de transfert
naïve exigerait des tables de taille
 : éliminer un sommet de domaine
 crée une clique
 de volume
. Quatre arbres KD-BVH simultanés appliquent la borne bilinéaire duale sur les 6 arêtes. Passe 1 :
plongée centroïde et DFS parallèle OpenMP certifiant l'état fondamental exact. Passe 2 : sommation exacte de
type #P dans
.
Oracle (20Q K4,
 états contre force brute) : à
, écart sur
 de
, sur
 de
 ; à
, écart sur
 de
.

Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables
4
Réel (
, génération 1311.4 ms, 4 × BVH 3280.4 ms, ~463 MiB) :
Passe 1
Passe 2
états évalués
fraction
12
776.626849
15.45
1.57 ms (2 329
nœuds)
46.42 ms
1 234 592
8
518.821104
41.48
1.52 ms
402.6 ms
—
5
326.095693
493.89
1.48 ms
14.99 s
—
L'élagage laisse passer
 de l'espace à
. La fraction évaluée croît (×12.6 puis ×43.6) en même
temps que le temps de Passe 2 (×8.7 puis ×37.1) quand  décroît : comportement attendu d'un BB dont le coût
suit le nombre d'états actifs. La variante K3 (60Q,
 états, ~280 MiB) donne Passe 1 = 0.17–0.30 ms (143
nœuds) et Passe 2 = 5.79 ms à
.
3.3 Somme de Minkowski et débruitage de Tweedie (TRILLION-TWEEDIE-40)
 en dimension 64, soit
 modes virtuels (
). Le
score est la log-vraisemblance du débruitage de Tweedie
, dont la forme exacte exige
 et
. La recherche gloutonne séquentielle échoue à cause des termes croisés
 (recouvrement non
orthogonal de 45 %) ; le BVH de Minkowski élague exactement.
Oracle (512 × 512 = 262 144 paires contre FP64) : à
, écarts de
 (moyenne),
 (
),
 (
) ; à
,
,
,
.
Réel (
 vecteurs, 281.5 TB FP32 naïfs, ~718 MiB) : glouton, erreur L2 de
 ; BVH Minkowski
exact, erreur L2 nulle en 6.76 ms (P1 = 1.99, P2 = 4.77),
, 6 416 évaluations sur
(fraction
). Trajectoire ODE EDM-Heun (8 pas,
) : distance à la cible décroissant
monotonement de 1.1412 (
) à 0.1958 (
) ; le pas final évalue 256 paires en 3.08 ms.
3.4 Meet-in-the-middle SU(4) (SU4-MITM-40)
 sur
 circuits SU(4) (matrices
 complexes, 128 octets), à invariance de phase globale
. La
borne de norme d'opérateur (section 2) rend l'élagage admissible malgré la non-commutativité. La variété
SU(4) est de dimension réelle 15, ce qui explique la décroissance lente des rayons d'enveloppe en haut du
BVH (voir section 6).
Oracle (512 × 512 = 262 144 circuits contre FP64) : à
, écart de score
, fidélité 0.999935,
certification obtenue ; à
,
, fidélité 0.999586, certification obtenue.
Réel (
 circuits, ~400 MiB) : la synthèse exacte porte la fidélité de 0.999587 (glouton) à 0.999718 (fraction
évaluée
). La compression de portes T par Dinkelbach (sans reconstruction d'index) réduit le coût
de 13 à 6 portes (fidélité 0.900352, ratio 0.112544) à ~900 ms/itération ; le rapport fidélité/ratio vaut
exactement 8, cohérent avec un dénominateur de coût
 à
.
4. Protocole de vérification
Trois niveaux indépendants, chacun pouvant échouer :
1. Oracle force brute [O] : le même moteur tourne sur une instance réduite où l'énumération FP64 est
possible ; on compare
,
,
 et les sorties propres au domaine. Les erreurs rapportées sont des
écarts absolus maximaux.
2. Exactitude sous fenêtre certifiée [X] : aux grandes tailles, les bornes étant admissibles (section 2), la
valeur est exacte sur
 ; elle hérite de la justesse de l'oracle pour la même chaîne de code.
3. Audit mémoire : -fsanitize=address,undefined, code de retour nul sur chaque moteur.
4. Identités arithmétiques [A] : dénombrements d'états et d'octets re-dérivés analytiquement (annexe A),
indépendamment des exécutions.
5. Latences [N] : mesurées sur la machine de référence (Linux 4.19-gvisor, 8 cœurs Haswell,
AVX2/FMA/F16C, 2 GiB), non reproductibles ailleurs en valeur absolue.

Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables
5
5. Récapitulatif
RAM de référence : 2 GiB. « Facteur virtuel » = espace d'états naïf stocké en identifiants divisé par la RAM de
la machine. Ce n'est pas un taux de compression de données, ni la preuve d'une simulation universelle :
UNIVERSE-320Q est une chaîne 1D de 16 blocs à couplages de rang 4, en régime basse/moyenne
température (
) ; Tweedie et SU(4) exploitent une structure
 ou
 de taille
.
L'apport est que, même en exploitant cette structure, le brute-force sur les interfaces coûterait
 à
opérations.
Moteur
Espace virtuel
RAM naïve
RAM réelle
Facteur
Erreur oracle
UNIVERSE-320Q
 B
604 MiB
0 (E) /
 (
)
160Q-OMEGA
 B
302 MiB
0 (E,
 à
)
YOTTABYTE-80Q-
K4
12.1 YB
463 MiB
0 (E) /
 (
)
EXABYTE-60Q-K3
9.2 EB
280 MiB
0 (E) /
 (
)
TRILLION-TWEED
IE-40
281.5 TB
718 MiB
 (m) /
 (
)
SU4-MITM-40
140.7 TB
400 MiB
 (score)
Figure 2. Branch-and-bound scaling on K4 (80Q): the evaluated fraction falls and the Pass-2 time rises together as  decreases.
6. Un résultat négatif : le bruit détruit l'élagage de Minkowski
En étendant la somme de Minkowski à trois voies (
) sur des variétés continues (tore 2D/4D plongé en 64D)
dans une ODE de diffusion, l'élagage exact fonctionne sur la cible exacte (
,
 : erreur L2 de
0.0755 à 0.000000,
, fraction
), mais casse dès qu'un bruit gaussien isotrope
 est ajouté. La distance hors-variété croît en
, ce qui élargit le rayon de coupure
 à
Si la variété est plus dense que
, ou si
, des milliards d'états deviennent simultanément
actifs dans la boule
, et le budget de Passe 2 devient intraitable. C'est une limite structurelle du pruning par
borne sur données bruitées. Le même effet apparaît en section 3.4 : quand le rayon racine du second étage
atteint 0.450, la certification exacte sur
 sature le plafond de 1 000 000 nœuds (certification nulle), alors
qu'elle certifie 100 % à
 en 38 938 ouvertures.
7. Ce qui n'est pas établi
Cette section est aussi importante que les résultats.

Évaluation exacte de fonctions de partition sur des espaces d'états non matérialisables
6
• Le  complet aux tailles astronomiques n'est pas force-bruté (impossible). Est établie l'exactitude sur la
fenêtre
 (section 1), héritée de l'oracle à taille traitable. L'égalité
 repose sur la décroissance
rapide des poids, observée, non prouvée.
• 320Q : l'exactitude de la représentation de rang
 n'est pas stress-testée à
 ; l'oracle porte sur
une chaîne plus courte.
• Latences : propres au nœud Haswell/2 GiB ; elles ne se transportent pas.
• Facteurs virtuels : ratios de matérialisation, non taux de compression sur données réelles.
• SU(4) : la certification n'est pas garantie pour tout rayon racine (section 6).
8. Conclusion
Un même principe suffit aux quatre moteurs : représenter un espace immense par un produit ou une somme
structurée, le borner par région avec des bornes admissibles (boîte, boule, Minkowski, norme d'opérateur),
n'élaguer que sous le seuil de la fenêtre thermique, puis sommer exactement les états retenus. Le lemme de
zéro faux négatif rend le pruning exact-sur-fenêtre ; les oracles force brute rendent cette exactitude mesurable ;
l'audit ASAN rend l'implémentation crédible. Les limites (masse hors fenêtre non bornée uniformément,
exactitude conditionnelle de
, échec sous bruit dense) sont explicites et délimitent la portée des chiffres
rapportés.
Annexe A : identités arithmétiques re-dérivées
Toutes vérifiées indépendamment des exécutions [A].
États :
,
,
,
,
 (via
).
Stockage naïf en identifiants :
• 320Q, ID 40 B :
 B ;
• 80Q, ID 10 B :
 B
 YB ;
• 60Q, ID 8 B :
 B
 EB ;
• Tweedie, 64D FP32 :
 B = 281.5 TB ;
• SU(4), matrice
 complexe :
 B = 140.7 TB.
Ratios à 2 GiB
 B :
 ;
;
.
Cohérence
entropique
:
à

(320Q),
,
, et
. À
,
, plus bas comme attendu pour une
distribution plus étalée.
