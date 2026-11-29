# Chapitre 1 : Définitions et notions fondamentales de l'automatisme (compléments)

Source : `Automatisme - Chap. 1.pdf` (18 diapos). Les numéros ci-dessous sont ceux des diapos.

---

## Diapo 10 : Structure générale d'un système automatisé

**Problème :** flou (schéma illisible).

**À ajouter :** version nette du schéma + rôle de chaque fonction.

```mermaid
flowchart LR
    subgraph INFO["Chaîne d'information (partie commande)"]
        A["Acquérir<br/>capteurs, IHM"] --> T["Traiter<br/>interface programmable"] --> C["Communiquer"]
    end
    subgraph ENERGIE["Chaîne d'énergie (partie opérative)"]
        AL["Alimenter<br/>source d'énergie"] --> D["Distribuer<br/>pré-actionneur"] --> CO["Convertir<br/>actionneur"] --> TR["Transmettre"] --> AC["Action exécutée<br/>état initial → état final"]
    end
    C -- "ordres" --> D
```

| Fonction | Chaîne | Rôle | Exemple (machine à laver) |
|---|---|---|---|
| Acquérir | information | recueillir les consignes et les mesures | bouton de programme, capteur de niveau d'eau |
| Traiter | information | décider quoi faire | programmateur (carte électronique) |
| Communiquer | information | envoyer les ordres, informer l'utilisateur | signal vers le relais, affichage |
| Alimenter | énergie | fournir l'énergie | prise secteur 230 V |
| Distribuer | énergie | aiguiller l'énergie vers l'actionneur sur ordre | relais, contacteur |
| Convertir | énergie | transformer l'énergie en mouvement, chaleur, lumière | moteur du tambour, résistance chauffante |
| Transmettre | énergie | amener le mouvement à la matière d'œuvre | courroie, tambour |

À retenir : l'**ordre** passe de la chaîne d'information vers la chaîne d'énergie, et la **mesure** remonte de la partie opérative vers la partie commande.

---

## Diapo 11 : Système en boucle ouverte, « Fonctionnement : »

**Problème :** texte manquant, schéma flou.

**À ajouter :**

```mermaid
flowchart LR
    C["Consigne<br/>durée du cycle (ex. 45 min)"] --> P["Processus<br/>lave-vaisselle"]
    P --> S["Sortie<br/>vaisselle lavée"]
    X["Perturbation<br/>niveau de saleté"] -.-> P
```

**Fonctionnement :**
1. L'utilisateur règle une **durée** (la consigne), par exemple 45 minutes.
2. Le lave-vaisselle fonctionne exactement pendant cette durée, puis s'arrête.
3. **Aucun capteur ne vérifie** si la vaisselle est propre : il n'y a pas de retour d'information (feedback).
4. Conséquence : vaisselle très sale → mal lavée ; vaisselle peu sale → énergie et eau gaspillées.

Idée clé : la sortie dépend **uniquement** de la consigne et du modèle choisi à l'avance, jamais du résultat réel.

Autres exemples : four à minuterie, ventilateur à vitesse fixe, feu tricolore à durées fixes.

---

## Diapo 12 : Système en boucle fermée, « Fonctionnement : »

**Problème :** texte manquant ; schéma flou et **tronqué** (le mot « propreté désirée » est coupé à gauche, le « capteur de propreté » est coupé en bas).

**À ajouter :** schéma complet.

```mermaid
flowchart LR
    C["Consigne<br/>propreté désirée"] --> E(("+ −"))
    E -->|"Erreur"| K["Contrôleur"]
    K -->|"Durée du cycle"| P["Processus<br/>lave-vaisselle"]
    P --> S["Sortie<br/>vaisselle propre"]
    S --> M["Capteur de propreté"]
    M -->|"Mesure (retour)"| E
```

**Fonctionnement :**
1. La **consigne** est le niveau de propreté souhaité.
2. Le **capteur** mesure la propreté réelle de la sortie.
3. Le **comparateur** calcule l'erreur : `erreur = consigne − mesure`.
4. Le **contrôleur** décide quoi faire : si l'erreur est grande, il prolonge le cycle ; si elle est quasi nulle, il l'arrête.
5. Le cycle recommence tant que l'erreur n'est pas annulée : c'est la **rétroaction** (feedback).

Idée clé : le système **corrige tout seul** les perturbations (vaisselle plus ou moins sale) grâce au capteur.

**Complément : régulation et asservissement.**
- *Régulation* : la consigne reste constante, on compense les perturbations (thermostat réglé à 20 °C).
- *Asservissement* : la consigne varie, la sortie doit la suivre (robot qui suit une trajectoire, servomoteur qui suit un angle demandé).
- Le cours emploie « asservissement » pour toute boucle fermée.

---

## Diapo 13 : Boucle ouverte et boucle fermée (tableau comparatif)

**Problème :** les deux colonnes de texte se confondent à l'écran.

**À ajouter :** version tabulée.

| Critère | Boucle ouverte | Boucle fermée |
|---|---|---|
| Structure | simple, faible coût | plus complexe |
| Précision | limitée (dépend du modèle initial) | élevée (correction automatique des erreurs) |
| Perturbations | sensible | corrigées efficacement |
| Stabilité | bonne de base, pas de retour donc pas d'oscillation | risque d'instabilité ou d'oscillations si mal réglé |
| Capteur de retour | non | oui |
| Usage typique | environnement sans perturbation | processus complexes ou perturbés |

---

## Diapo 14 : Les capteurs (tableau de 37 modules)

**Problème :** image seule, sans légende ni explication. Elle mélange en réalité des **capteurs** (entrées), des **actionneurs** (sorties) et un **pré-actionneur** (le relais).

**À ajouter :** c'est le kit classique de 37 modules pour Arduino. Les noms sont ceux de la diapo. Les modules de type « numérique » donnent 0 ou 1 (`digitalRead`), les « analogiques » donnent une valeur de 0 à 1023 sur 10 bits (`analogRead`). Beaucoup de modules offrent les deux sorties, avec un potentiomètre pour régler le seuil.

### A. Capteurs (entrées) : 27 modules

**Température et humidité**

| Module | Ce qu'il mesure | Signal |
|---|---|---|
| TEMP 18B20 | température (DS18B20, bus 1-Wire) | numérique |
| Analog temp | température (thermistance) | analogique |
| Digital temp | dépassement d'un seuil de température | numérique |
| temp and humidity | température + humidité de l'air (DHT11) | numérique (1 fil) |

**Lumière et infrarouge**

| Module | Ce qu'il mesure | Signal |
|---|---|---|
| photoresistor | intensité lumineuse (photorésistance) | analogique |
| Flame | présence d'une flamme (rayonnement infrarouge) | analogique + numérique |
| Tracking | ligne noire ou blanche sous le robot (infrarouge réfléchi) | numérique |
| Avoid | obstacle proche devant le robot (infrarouge réfléchi) | numérique |
| IR receiver | signal d'une télécommande infrarouge | numérique |
| Light blocking | passage d'un objet dans une fente (barrière optique) | numérique |

**Son**

| Module | Ce qu'il mesure | Signal |
|---|---|---|
| Bigsound | niveau sonore (micro + comparateur) | analogique + numérique |
| Small sound | niveau sonore, autre version du micro | analogique + numérique |

**Champ magnétique**

| Module | Ce qu'il mesure | Signal |
|---|---|---|
| Hall magnetic | présence d'un aimant (effet Hall) | numérique |
| Linear Hall | intensité du champ magnétique | analogique |
| Analog Hall | intensité du champ magnétique | analogique |
| Reed switch | présence d'un aimant (interrupteur à lames) | numérique |
| Mini Reed | idem, format réduit | numérique |

**Mouvement, choc et position**

| Module | Ce qu'il mesure | Signal |
|---|---|---|
| Tilt switch | inclinaison du module | numérique |
| Ball switch | inclinaison ou secousse (contact à bille) | numérique |
| Shock | choc ou vibration | numérique |
| Tap module | tapotement ou choc léger | numérique |
| Light Cup | inclinaison, avec une LED intégrée (à vérifier sur la fiche du kit) | numérique |
| Rotary encoders | rotation et sens de rotation d'un axe (+ bouton) | numérique |
| JoyStick XY | position en X et Y d'un manche (+ bouton) | 2 analogiques + 1 numérique |

**Contact et mesure du vivant**

| Module | Ce qu'il mesure | Signal |
|---|---|---|
| Button | appui sur un bouton | numérique |
| Touch | contact avec un doigt ou un conducteur | numérique |
| Heartbeat | pouls au bout du doigt (optique) | analogique |

### B. Modules de sortie : 10 modules

| Module | Nature | Rôle |
|---|---|---|
| Relay | **pré-actionneur** | commute une charge de puissance depuis un signal 5 V |
| RGB LED, SMD RGB | actionneur lumineux | LED tricolore, on mélange rouge, vert, bleu |
| 7Color flash | actionneur lumineux | LED qui clignote seule en changeant de couleur |
| Two-color (×2) | actionneur lumineux | LED bicolore rouge/verte |
| Laser emit | actionneur lumineux | diode laser |
| TR emission | émetteur infrarouge (probablement « IR emission » ; à vérifier) | envoie un signal infrarouge, pour piloter un appareil |
| Buzzer | actionneur sonore | émet un son dès qu'il est alimenté |
| Passive buzzer | actionneur sonore | émet un son à la fréquence imposée par le programme (`tone()`) |

À retenir : un **capteur** transforme une grandeur physique en signal électrique ; un **actionneur** fait l'inverse. Les capteurs à 3 broches ont toujours `S` (signal), `+` (alimentation) et `−` (masse).

---

## Diapo 15 : Les pré-actionneurs

**Problème :** quatre images avec une légende, sans aucun texte explicatif.

**À ajouter :**

**Rôle.** Une carte de commande (Arduino, API) délivre un courant **faible** : une broche d'Arduino Uno donne au plus 40 mA. Un moteur ou une vanne demande bien plus. Le pré-actionneur reçoit l'**ordre** (signal faible) et **distribue l'énergie de puissance** à l'actionneur. Il ne produit pas lui-même le travail.

| Image | Nom | Énergie commandée | Fonction |
|---|---|---|---|
| module rouge (en haut à gauche) | driver moteur L298N | électrique, courant continu | double pont en H : commande **deux moteurs CC**, sens de rotation et vitesse (par PWM), jusqu'à 2 A par canal |
| carte bleue empilable | driver moteur (shield) | électrique, courant continu | même rôle, format qui s'empile sur la carte Arduino |
| bloc noir | distributeur pneumatique | air comprimé | dirige l'air vers un côté ou l'autre d'un vérin, commandé par un électroaimant |
| bloc gris | contacteur | électrique, forte puissance | relais de puissance : une petite bobine commandée ferme de gros contacts (moteurs industriels) |

**Test pour ne pas confondre :** si l'élément *transforme l'énergie en mouvement*, c'est un actionneur ; s'il *aiguille ou commute l'énergie* sur ordre, c'est un pré-actionneur.

---

## Diapo 16 : Capteurs et actionneurs, les actionneurs

**Problème :** image seule (titre « Actuators », légendes partiellement en arabe), pas de texte.

**À ajouter :**

| Actionneur | Énergie d'entrée | Mouvement produit | Usage | Pré-actionneur associé |
|---|---|---|---|---|
| Vérin pneumatique | air comprimé | translation | pinces, presses légères | distributeur pneumatique |
| Vérin hydraulique | huile sous pression | translation, très grande force | engins de chantier | distributeur hydraulique |
| Actionneur (vérin) électrique | électricité | translation | portail, lit médicalisé | contacteur ou driver |
| Motoréducteur | électricité | rotation lente, couple élevé | roues d'un robot | driver moteur (L298N) |
| Électrovanne | électricité | ouvre ou ferme le passage d'un fluide | remplissage d'une machine à laver | relais |
| Servomoteur | électricité | rotation à un **angle commandé** | bras robot, orientation d'un capteur | aucun : il contient son électronique, on le pilote par un signal PWM |

**Correction : le servomoteur est un actionneur.** Dans le cahier il est rangé sous les pré-actionneurs : c'est une erreur, le cours le classe bien parmi les actionneurs. Il contient d'ailleurs un petit asservissement : un potentiomètre mesure l'angle réel et l'électronique corrige l'écart, ce qui en fait une boucle fermée.

---

## Diapo 18 : Vocabulaire clé du chapitre

**Problème :** cinq termes sont listés mais **jamais définis** dans le chapitre : API, PID, Feedback, TOP-DOWN, BOTTOM-UP.

**À ajouter :**

- **API** (Automate Programmable Industriel) : calculateur robuste qui pilote une machine en lisant des capteurs et en commandant des actionneurs (voir chapitre 2, § 2.4).
- **Feedback (rétroaction)** : information sur la sortie réelle, mesurée par un capteur et renvoyée vers l'entrée pour être comparée à la consigne. Sans feedback, la boucle est ouverte.
- **PID** : correcteur de la boucle fermée, qui agit sur l'erreur `e(t) = consigne − mesure` par trois actions :
  - **P** (proportionnel) : réagit à l'erreur **présente** ; plus l'écart est grand, plus la correction est forte.
  - **I** (intégral) : cumule l'erreur **passée** ; il élimine l'écart résiduel.
  - **D** (dérivé) : réagit à la **vitesse de variation** de l'erreur ; il anticipe et amortit les oscillations.

  `commande(t) = Kp·e(t) + Ki·∫e(t)dt + Kd·de(t)/dt`, où Kp, Ki, Kd sont les réglages. Mal réglé, il fait osciller le système.
- **Top-down** : analyse **du général au détail** : on part du système entier, on le découpe en sous-systèmes, puis en composants.
- **Bottom-up** : démarche inverse, **des composants vers le système** : on assemble des éléments déjà maîtrisés pour construire l'ensemble.

---

## Auto-test (avec réponses)

1. Un four à minuterie est-il en boucle ouverte ou fermée ? **Ouverte** : aucun capteur ne mesure la cuisson.
2. Quelle différence entre un actionneur et un pré-actionneur ? L'actionneur **produit** l'action (mouvement, chaleur) ; le pré-actionneur **distribue** l'énergie à l'actionneur sur ordre.
3. Dans `e = consigne − mesure`, que signifie `e = 0` ? La sortie a atteint la consigne : le contrôleur n'a plus rien à corriger.
