# Chapitre 3 : Concepts fondamentaux de la robotique (compléments)

Source : `Automatisme - Chap. 3.pdf` (12 diapos). La diapo 1 est la page de titre et la diapo 4 un sommaire.

---

## Diapos 2 et 3 : doublons

**Problème :** doublon. Ces deux diapos (schéma d'un API et cycle automate) viennent du chapitre 2 (§ 2.4). Elles peuvent être supprimées ici ; le cycle automate est repris utilement à la diapo 8.

---

## Diapo 6 : Classification des robots (tableau)

**Problème :** le tableau n'a que 5 catégories, alors que les 9 photos de la diapo suivante en illustrent davantage.

**À ajouter :** deux catégories manquantes.

| Catégorie | Description | Exemples |
|---|---|---|
| Robots médicaux et de service | assistent des personnes (soin, transport de patients, nettoyage) | robot de soin, robot aspirateur |
| Robots de loisir et de compagnie | divertissent ou accompagnent, souvent éducatifs | robot chien jouet |

---

## Diapo 7 : Neuf photos de robots

**Problème :** neuf photos avec une légende mais sans explication ; deux légendes sont fautives (« iRobot Rumba » → **Roomba** ; « Riba Medical Robot » s'écrit **RIBA**).

**À ajouter :**

| N° | Robot | Catégorie | Ce qu'il illustre |
|---|---|---|---|
| 1 | ABB Robot | industriel | bras articulé fixe à plusieurs axes : soudure, peinture, palettisation |
| 2 | Asimo | humanoïde | marche sur deux jambes, monte des escaliers, imite la morphologie humaine |
| 3 | HRP-4C | humanoïde | robot de recherche à apparence humaine, avec des mouvements fins du visage et du corps |
| 4 | iRobot **Roomba** | mobile (de service) | robot aspirateur à roues : capteurs de choc, de vide et de saleté |
| 5 | Mars Rover | mobile | rover d'exploration planétaire ; autonomie partielle, car la communication avec la Terre prend plusieurs minutes |
| 6 | Predator | drone | drone aérien téléopéré à distance |
| 7 | **RIBA** (robot médical) | médical | robot de soin qui soulève et déplace un patient |
| 8 | TALON | mobile à chenilles | robot téléopéré qui roule sur terrain difficile, utilisé pour des tâches dangereuses |
| 9 | Zoomer Robot Dog | loisir | robot jouet en forme de chien, capteurs et comportements simples |

Ce que montre l'ensemble : **tous ont des capteurs, des actionneurs et un programme**, mais leur **degré d'autonomie** varie : du robot industriel qui répète un geste au rover qui décide seul de son trajet.

---

## Diapo 8 : Architecture fonctionnelle (PDA) : complément

**À ajouter :** correspondance entre les deux cycles de la diapo.

| Cycle fonctionnel d'un robot | Cycle automate | Exemple : robot qui évite les obstacles |
|---|---|---|
| Perception | Acquisition | lire le capteur ultrason |
| Décision | Traitement | « distance < 15 cm ? » |
| Action | Action (mise à jour des sorties) | reculer, puis tourner |

La différence tient au **degré d'autonomie** : un automate suit une séquence prévue, un robot adapte sa décision à un environnement changeant.

---

## Diapo 9 : Degrés de liberté, actionneurs et effecteurs

**Problème :** l'image annotée du robot humanoïde est illisible, et il n'y a aucun exemple chiffré.

**À ajouter :**

**Compter les degrés de liberté (DDL).** Un DDL est un mouvement indépendant (rotation ou translation).
- Un solide libre dans l'espace a **6 DDL** : 3 translations (x, y, z) et 3 rotations.
- Un **bras industriel à 6 axes** a 6 DDL : il peut placer et **orienter** sa pince n'importe où (dans sa zone d'accès).
- Un petit **bras à 4 servomoteurs** a 4 DDL : chaque servomoteur apporte 1 DDL de rotation.
- Un **robot à 2 roues** évolue dans un plan avec 3 variables de position (`x`, `y`, orientation `θ`) mais ne dispose que de **2 commandes** (avancer, tourner) : il ne peut pas se déplacer de côté.
- Un humanoïde en possède souvent plus de 20 (bras, jambes, tête), d'où la difficulté de le commander.

**Chaîne de mouvement :** actionneur (moteur) → articulation → segment (bras) → **effecteur** (pince, ventouse, outil).

| Élément | Rôle | Exemple |
|---|---|---|
| Actionneur | produit le mouvement | servomoteur, moteur pas à pas, vérin |
| Articulation | permet un DDL | épaule, coude, poignet |
| Effecteur | agit sur l'environnement | pince, ventouse, outil de soudure, caméra |

---

## Diapo 10 : Les capteurs en robotique

**Problème :** le tableau dit *ce que* mesure chaque capteur mais pas *comment*.

**À ajouter :**

| Capteur | Principe | Exemple chiffré |
|---|---|---|
| Ultrason (HC-SR04) | émet une impulsion à 40 kHz et mesure le temps `t` de l'écho ; `d = v × t / 2`, avec `v = 343 m/s = 0,0343 cm/µs` | `t = 1166 µs` → `d = 1166 × 0,0343 / 2 ≈ 20 cm` |
| Infrarouge | une LED infrarouge éclaire, un récepteur mesure ce qui revient ; une surface **claire** réfléchit, une surface **sombre** absorbe | ligne noire sur sol blanc : le capteur « voit » moins de lumière sur la ligne |
| Caméra | une matrice de pixels fournit une image que le programme analyse (couleur, forme) | détecter une balle rouge |
| Centrale inertielle (IMU) | accéléromètre + gyroscope (parfois magnétomètre) : accélération et vitesse de rotation, d'où l'orientation | garder l'équilibre |
| Encodeur rotatif | un disque à fentes produit des impulsions à chaque rotation ; on compte les impulsions | 20 impulsions par tour, roue de 6,5 cm : 1 impulsion ≈ 1 cm parcouru |

**Odométrie :** estimer la position d'un robot en additionnant les déplacements mesurés par les encodeurs. L'erreur s'accumule avec le temps, d'où l'intérêt de la boucle fermée et des autres capteurs.

---

## Diapo 11 : Notions élémentaires de cinématique

**Problème :** définitions sans **aucune figure ni formule**.

**À ajouter :** bras plan à 2 segments de longueurs `L1` et `L2`, articulations d'angles `θ1` (à la base, par rapport à l'axe x) et `θ2` (au coude, par rapport au premier segment).

**Modèle géométrique direct** (angles → position de la pince) :

```
x = L1·cos(θ1) + L2·cos(θ1 + θ2)
y = L1·sin(θ1) + L2·sin(θ1 + θ2)
```

**Exemple :** `L1 = 10 cm`, `L2 = 8 cm`, `θ1 = 30°`, `θ2 = 45°`.
- `x = 10·cos 30° + 8·cos 75° ≈ 8,66 + 2,07 ≈ 10,73 cm`
- `y = 10·sin 30° + 8·sin 75° ≈ 5,00 + 7,73 ≈ 12,73 cm`

**Modèle géométrique inverse** (position → angles) :

```
cos(θ2) = (x² + y² − L1² − L2²) / (2·L1·L2)
θ2 = ± arccos( cos θ2 )
θ1 = atan2(y, x) − atan2( L2·sin θ2 , L1 + L2·cos θ2 )
```

Vérification avec le point précédent : `cos θ2 = (115,15 + 161,98 − 100 − 64) / 160 ≈ 0,707`, donc `θ2 = 45°` ; puis `θ1 ≈ 49,87° − 19,87° = 30°`.

**Direct et inverse n'ont pas les mêmes propriétés :**

| | Direct | Inverse |
|---|---|---|
| Question | où est la pince ? | quels angles pour atteindre ce point ? |
| Solutions | **une seule** | **zéro, une ou plusieurs** |
| Difficulté | simple (trigonométrie) | plus complexe |

- Deux solutions (signe `±` de `θ2`) : le **coude en haut** ou le **coude en bas**.
- Le point est atteignable si `|L1 − L2| ≤ √(x² + y²) ≤ L1 + L2`. Ici : entre 2 cm et 18 cm de la base.

```python
from math import cos, sin, acos, atan2, radians, degrees, hypot

def direct(L1, L2, t1, t2):
    t1, t2 = radians(t1), radians(t2)
    return (L1*cos(t1) + L2*cos(t1+t2), L1*sin(t1) + L2*sin(t1+t2))

def inverse(L1, L2, x, y):
    c2 = (x*x + y*y - L1*L1 - L2*L2) / (2*L1*L2)
    if abs(c2) > 1:
        return None                      # point hors de portée
    t2 = acos(c2)                        # solution « coude en haut »
    t1 = atan2(y, x) - atan2(L2*sin(t2), L1 + L2*cos(t2))
    return degrees(t1), degrees(t2)

print(direct(10, 8, 30, 45))             # (10.73..., 12.72...)
print(inverse(10, 8, 10.73, 12.73))      # (≈30, ≈45)
```

---

## Auto-test (avec réponses)

1. Un robot à 2 roues motrices a combien de DDL commandables ? **2** (avancer, tourner), pour 3 variables de position (`x`, `y`, `θ`).
2. Pourquoi l'odométrie dérive-t-elle ? Chaque mesure d'encodeur a une petite erreur, et les erreurs **s'additionnent** à chaque déplacement.
3. Pourquoi y a-t-il parfois deux solutions pour le modèle inverse ? Un même point peut être atteint avec le coude en haut ou en bas.
