# Chapitre 2 : Concepts et architecture des systèmes automatisés (compléments)

Source : `Automatisme - Chap. 2.pdf` (18 diapos). Les diapos 2 et 18 sont des sommaires (rien à ajouter).

---

## Diapos 3 et 4 : Logique combinatoire et logique séquentielle

**Problème :** manquant. Aucun exemple, la « mémoire » de la logique séquentielle n'est pas expliquée, et les « circuits usuels » (additionneurs, multiplexeurs…) sont cités sans contenu.

**À ajouter :**

| | Combinatoire | Séquentielle |
|---|---|---|
| La sortie dépend de | des entrées **actuelles** seulement | des entrées actuelles **et de l'état précédent** |
| Mémoire | non | oui (bascules) |
| Formule | `S = f(E)` | `S = f(E, état précédent)` |
| Exemple | alarme : `S = A · B` (deux capteurs actifs en même temps) | feu tricolore, interrupteur à bouton poussoir (un appui allume, le suivant éteint) |

**La bascule : l'élément de mémoire.** Une bascule conserve un bit (0 ou 1) tant qu'on ne le modifie pas.
- **Bascule RS** (`S` = Set, mise à 1 ; `R` = Reset, mise à 0) :

| S | R | Q (sortie) |
|---|---|---|
| 0 | 0 | inchangée (**mémoire**) |
| 1 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 1 | interdit (état indéterminé) |

- **Bascule D** : copie l'entrée `D` sur `Q` à chaque front de l'horloge, puis garde la valeur.
- On assemble des bascules pour faire des **registres** (mémoriser un mot) et des **compteurs**.

**Circuits combinatoires usuels** (bits `A`, `B`) :

| Circuit | Rôle | Équations |
|---|---|---|
| Demi-additionneur | additionne 2 bits | somme `S = A ⊕ B`, retenue `C = A · B` |
| Additionneur complet | additionne 2 bits + une retenue d'entrée `Cin` | `S = A ⊕ B ⊕ Cin`, `Cout = A·B + Cin·(A ⊕ B)` |
| Demi-soustracteur | calcule `A − B` sur 1 bit | différence `D = A ⊕ B`, emprunt `E = Ā · B` |
| Multiplexeur 2→1 | choisit une entrée parmi deux selon un bit de sélection `a` | `S = ā · E0 + a · E1` |
| Démultiplexeur 1→2 | envoie une entrée vers l'une de deux sorties selon `a` | `S0 = ā · E`, `S1 = a · E` |
| Comparateur 1 bit | compare `A` et `B` | égalité : `A ⊙ B` (XNOR), `A > B` : `A · B̄` |

---

## Diapo 6 (compléments) : lois de De Morgan

**Problème :** absentes alors qu'elles servent à simplifier et à passer d'une porte à l'autre.

**À ajouter :**

$$\overline{A + B} = \overline{A} \cdot \overline{B} \qquad\qquad \overline{A \cdot B} = \overline{A} + \overline{B}$$

Règle pratique : on **inverse** chaque variable et on **change** le ET en OU (ou l'inverse). Conséquences : `NOR = Ā·B̄` et `NAND = Ā + B̄`. On peut construire toutes les autres portes avec des NAND seules.

---

## Diapos 4 et 8 (compléments) : tableaux de Karnaugh

**Problème :** cités (« Table de vérité et tableaux de Karnaugh ») mais jamais expliqués.

**À ajouter : méthode.**
1. Reporter la table de vérité dans un tableau où les lignes et colonnes sont rangées en **code de Gray** (une seule variable change entre deux cases voisines : 00, 01, 11, 10).
2. **Regrouper les 1** en rectangles de 1, 2, 4 ou 8 cases (puissances de 2), les plus gros possibles. Le tableau est « enroulé » : le bord gauche touche le bord droit, le haut touche le bas.
3. Pour chaque groupe, garder les variables qui **ne changent pas** dans le groupe. Les autres disparaissent.
4. Faire la somme (OU) des termes obtenus.

**Exemple.** `f(A,B,C)` vaut 1 pour `ABC` = 001, 011, 110, 111 et 0 ailleurs.

| A \ BC | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **0** | 0 | **1** | **1** | 0 |
| **1** | 0 | 0 | **1** | **1** |

- Groupe {001, 011} : `A = 0` et `C = 1` ne changent pas, `B` change → terme `Ā · C`.
- Groupe {110, 111} : `A = 1` et `B = 1` ne changent pas, `C` change → terme `A · B`.
- Résultat : `f = Ā·C + A·B` (c'est un **multiplexeur** : `f = C` si `A = 0`, `f = B` si `A = 1`).
- Le groupe {011, 111} (`B·C`) est inutile : ses cases sont déjà couvertes.

---

## Diapo 11 : Les règles du GRAFCET

**Problème :** texte minuscule, presque illisible ; la **règle 5** de la norme est absente.

**À ajouter :** version lisible.

1. **Situation initiale.** Les étapes actives au démarrage (mise sous tension) sont les **étapes initiales**, dessinées en **double carré**.
2. **Franchissement d'une transition.** Une transition est franchissable si **toutes** les étapes qui la précèdent sont actives **et** si sa réceptivité est vraie. Une transition franchissable est **obligatoirement franchie**.
3. **Évolution des étapes actives.** Franchir une transition **active** toutes les étapes suivantes et **désactive** toutes les étapes précédentes, simultanément.
4. **Franchissements simultanés.** Plusieurs transitions franchissables en même temps sont franchies en même temps.
5. **Complément : activation et désactivation simultanées.** Si une même étape doit être désactivée et activée au même instant, elle **reste active**.

**Notation de la temporisation :** `t1/X2/3s` se lit « 3 secondes après l'activation de l'étape 2 ».

---

## Diapo 12 : Exemple du feu piéton

**Problème :** **incohérence de numérotation** (correction). Les étapes sont numérotées 1, 2, 3 (la 1 est initiale), mais le texte dit « retour à l'étape 0 », qui n'existe pas. Le support de cours numérote 0, 1, 2 : les deux versions sont bonnes, mais il faut en choisir **une**. Voici la version 1-2-3, cohérente avec le schéma de la diapo.

**À ajouter :** GRAFCET complet.

```
   ╔═══╗
   ║ 1 ║── Voiture : VERT   Piéton : ROUGE
   ╚═╤═╝
     ┿─ bp  (bouton piéton pressé)
   ┌───┐
   │ 2 │── Voiture : ORANGE   Piéton : ROUGE   (lance t1)
   └─┬─┘
     ┿─ t1/X2/3s
   ┌───┐
   │ 3 │── Voiture : ROUGE   Piéton : VERT   (lance t2)
   └─┬─┘
     ┿─ t2/X3/15s
     └──► retour à l'étape 1
```

| Étape | Actions | Transition suivante | Réceptivité |
|---|---|---|---|
| 1 (initiale) | voiture verte, piéton rouge | vers 2 | `bp` |
| 2 | voiture orange, piéton rouge | vers 3 | `t1/X2/3s` |
| 3 | voiture rouge, piéton vert | vers 1 | `t2/X3/15s` |

**Traduction en C (Arduino).** Un GRAFCET se code naturellement avec une variable d'étape et un `switch` (c'est une machine à états, voir chapitre 4).

```cpp
// Feu piéton : 1 = voiture verte, 2 = orange, 3 = rouge
const int V_VERT = 4, V_ORANGE = 3, V_ROUGE = 2;
const int P_ROUGE = 5, P_VERT = 6, BP = 7;

int etape = 1;
unsigned long debutEtape = 0;

void aller(int e) { etape = e; debutEtape = millis(); }

void setup() {
  for (int p = 2; p <= 6; p++) pinMode(p, OUTPUT);
  pinMode(BP, INPUT_PULLUP);            // bouton entre la broche 7 et GND (appui = LOW)
}

void loop() {
  unsigned long ecoule = millis() - debutEtape;
  switch (etape) {
    case 1:
      digitalWrite(V_VERT, HIGH); digitalWrite(V_ORANGE, LOW);  digitalWrite(V_ROUGE, LOW);
      digitalWrite(P_ROUGE, HIGH); digitalWrite(P_VERT, LOW);
      if (digitalRead(BP) == LOW) aller(2);          // réceptivité : bp
      break;
    case 2:
      digitalWrite(V_VERT, LOW);  digitalWrite(V_ORANGE, HIGH); digitalWrite(V_ROUGE, LOW);
      if (ecoule >= 3000) aller(3);                  // réceptivité : 3 s écoulées
      break;
    case 3:
      digitalWrite(V_ORANGE, LOW); digitalWrite(V_ROUGE, HIGH);
      digitalWrite(P_ROUGE, LOW);  digitalWrite(P_VERT, HIGH);
      if (ecoule >= 15000) aller(1);                 // réceptivité : 15 s écoulées
      break;
  }
}
```

---

## Diapo 14 : API, schéma de principe (composants)

**Problème :** schéma sans aucune explication.

**À ajouter :** lecture du schéma, de gauche à droite.

| Bloc du schéma | Rôle |
|---|---|
| Alimentation CA/CC | transforme le courant du secteur (alternatif) en tension continue pour l'automate |
| Capteurs | fournissent les informations du processus (présence, température, position) |
| Interface d'entrées | adapte et isole les signaux des capteurs pour les rendre lisibles par l'automate |
| Modules des entrées | enregistrent l'état des entrées |
| Unité de traitement (CPU) | exécute le programme et décide |
| RAM (mémoire) | stocke le programme, les variables et l'état des entrées/sorties |
| Bus entrées/sorties | relie tous les modules, c'est la « route » des données |
| Modules des sorties | mémorisent les ordres à envoyer |
| Interface de sorties | amplifie et isole les ordres pour commander les pré-actionneurs |
| Pré-actionneurs | distribuent l'énergie aux actionneurs |
| « Ordres » et « Compte-rendus » | les ordres vont de l'automate vers la machine ; les comptes rendus reviennent de la machine vers l'automate |

---

## Diapo 15 : API, « PLC Working Circuit Diagram »

**Problème :** schéma entièrement en anglais, sans explication.

**À ajouter :** traduction et lecture.

| Anglais | Français |
|---|---|
| Inputs (Sensors & Switches) | Entrées : capteurs et interrupteurs (capteur de proximité, bouton poussoir, fin de course, capteur de température) |
| Input Module (digital & analog inputs) | module d'entrées numériques et analogiques |
| CPU (Central Processing Unit) | unité centrale de traitement |
| Memory, program storage | mémoire de programme |
| Output Module (digital & analog outputs) | module de sorties numériques et analogiques |
| Outputs (Actuators & control devices) | sorties : actionneurs et organes de commande (moteur, électrovanne, voyant, relais) |
| Programming & monitoring | console de programmation et de supervision (ordinateur relié par un port de communication) |
| Power supply 24 V DC / 120 V AC | alimentation 24 V continu ou 120 V alternatif |
| Controlled machine / process | machine ou processus commandé |

**Enchaînement :** capteurs → signaux d'entrée → module d'entrées → CPU (lit la mémoire de programme) → module de sorties → signaux de sortie → actionneurs → processus, qui agit à son tour sur les capteurs.

---

## Diapo 16 : Cycle automate (compléments)

**Problème :** le cycle est expliqué, mais pas **comment on programme** un API.

**À ajouter :** la norme CEI 61131-3 définit les langages d'automates.

| Langage | Description |
|---|---|
| **Ladder (LD)** | « schéma à contacts », qui ressemble à un schéma électrique |
| **FBD** | schéma en blocs fonctionnels reliés par des fils |
| **ST** | texte structuré, proche du Pascal ou du C |
| **SFC** | traduction directe du **GRAFCET** |
| **IL** | liste d'instructions, de type assembleur (langage ancien) |

**Exemple : marche/arrêt avec auto-maintien** (c'est de la logique **séquentielle**) :

`Moteur = (Marche + Moteur) · Arrêt̄`

- Appui sur `Marche` → `Moteur = 1`.
- Une fois `Moteur = 1`, la sortie se **maintient elle-même** même quand on lâche `Marche` : c'est la mémoire.
- Appui sur `Arrêt` → `Moteur = 0`.

---

## Auto-test (avec réponses)

1. Un additionneur complet de 2 bits plus une retenue : quelle équation pour la retenue de sortie ? `Cout = A·B + Cin·(A ⊕ B)`.
2. Pourquoi la bascule RS n'accepte-t-elle pas `S = R = 1` ? Elle devrait mettre la sortie à 1 **et** à 0 en même temps : l'état est indéterminé.
3. Dans le feu piéton, que se passe-t-il si `bp` est pressé pendant l'étape 3 ? Rien : la transition 1→2 ne peut être franchie que si l'étape **1** est active.
