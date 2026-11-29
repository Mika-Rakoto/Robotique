# Chapitre 4 : La programmation en robotique (compléments)

Source : `Automatisme - Chap. 4.pdf` (14 diapos). Les diapos 1 et 3 sont la page de titre et un sommaire ; les diapos 4 à 9 (définitions, langages, paradigmes) sont complètes.

> **Brochage commun.** Les extraits de code utilisent les mêmes broches que le mini-projet du chapitre 5 (voir `complements/chap5-arduino.md`) : moteurs sur le L298N, capteur HC-SR04 sur 9 et 10.

---

## Diapo 2 : doublon

**Problème :** doublon. C'est la diapo « À retenir » du chapitre 3. Elle peut être supprimée ici.

---

## Diapo 10 : Boucle perception-décision-action

**Problème :** le pseudocode est donné sans explication.

**À ajouter :**

```
initialiser()                                  ← setup() sur Arduino
tant que vrai:                                 ← loop() sur Arduino : boucle infinie
    donnees = lire_capteurs()                  ← PERCEPTION
    decision = calculer_strategie(donnees)     ← DÉCISION
    commander_actionneurs(decision)            ← ACTION
    attendre(dt)                               ← période de la boucle
```

- `initialiser()` s'exécute **une seule fois** (configuration des broches, démarrage de la liaison série).
- `attendre(dt)` fixe la **période** du cycle : avec `dt = 50 ms`, le robot réagit environ 20 fois par seconde. Trop long, il réagit tard ; trop court, il gaspille du calcul et peut lire un capteur plus vite qu'il ne répond (le HC-SR04 demande environ 60 ms entre deux mesures).
- C'est exactement la structure de tout programme Arduino et celle du cycle automate (acquisition, traitement, sorties).

---

## Diapo 11 : Machine à états finis (FSM)

**Problème :** le schéma (LED OFF / LED ON / LED BLINK) est flou et sans explication.

**À ajouter :**

**Une FSM se décrit par 4 éléments :** les **états** (le système est dans un seul à la fois), un **état initial**, les **événements** (conditions issues des capteurs) et les **transitions** (changement d'état quand un événement se produit), éventuellement avec des **actions**.

**Exemple de la diapo : une LED avec surveillance de batterie.** Événements : `Bouton` (appui), `Batt Low` (batterie faible), `Batt High` (batterie de nouveau correcte).

```mermaid
stateDiagram-v2
    [*] --> LED_OFF
    LED_OFF --> LED_ON : Bouton
    LED_ON --> LED_OFF : Bouton
    LED_OFF --> LED_BLINK : Batt Low
    LED_ON --> LED_BLINK : Batt Low
    LED_BLINK --> LED_BLINK : Δt écoulé (inverser la LED)
    LED_BLINK --> LED_OFF : Batt High, si l'état précédent était OFF
    LED_BLINK --> LED_ON : Batt High, si l'état précédent était ON
```

| État actuel | Événement | Nouvel état |
|---|---|---|
| LED_OFF | Bouton | LED_ON |
| LED_ON | Bouton | LED_OFF |
| LED_OFF ou LED_ON | Batt Low | LED_BLINK (en **mémorisant** l'état d'origine) |
| LED_BLINK | Δt écoulé | LED_BLINK (la LED change d'état) |
| LED_BLINK | Batt High | l'**état précédent** mémorisé (la case « décision mémoire » du schéma) |

Le dernier point montre que l'état de retour **n'est pas fixe** : il faut une variable qui retient l'état précédent.

**Code Arduino.** La batterie est simulée par un potentiomètre sur `A0` ; le bouton relie la broche 2 à GND.

```cpp
const int LED = 13, BOUTON = 2, BATT = A0;
enum Etat { LED_OFF, LED_ON, LED_BLINK };
Etat etat = LED_OFF, precedent = LED_OFF;
int dernierBouton = HIGH;
unsigned long dernierClignote = 0;
const unsigned long DT = 300;

bool boutonAppuye() {                       // vrai une seule fois par appui
  int lu = digitalRead(BOUTON);
  bool appui = (dernierBouton == HIGH && lu == LOW);
  dernierBouton = lu;
  delay(5);                                 // anti-rebond sommaire
  return appui;
}
bool battFaible() { return analogRead(BATT) < 300; }

void setup() {
  pinMode(LED, OUTPUT);
  pinMode(BOUTON, INPUT_PULLUP);
}

void loop() {
  switch (etat) {
    case LED_OFF:
      digitalWrite(LED, LOW);
      if (battFaible())        { precedent = LED_OFF; etat = LED_BLINK; }
      else if (boutonAppuye()) { etat = LED_ON; }
      break;
    case LED_ON:
      digitalWrite(LED, HIGH);
      if (battFaible())        { precedent = LED_ON; etat = LED_BLINK; }
      else if (boutonAppuye()) { etat = LED_OFF; }
      break;
    case LED_BLINK:
      if (millis() - dernierClignote >= DT) {
        dernierClignote = millis();
        digitalWrite(LED, !digitalRead(LED));
      }
      if (!battFaible()) etat = precedent;  // Batt High : retour à l'état précédent
      break;
  }
}
```

Amélioration : utiliser deux seuils différents (par exemple `< 300` pour « faible », `> 350` pour « correcte »), sinon la valeur qui oscille autour du seuil fait basculer l'état en continu (hystérésis).

**Autre exemple : le robot évitant les obstacles** (support de cours § 4.2).

```mermaid
stateDiagram-v2
    [*] --> AVANCER
    AVANCER --> RECULER : distance < 15 cm
    RECULER --> TOURNER : durée écoulée
    TOURNER --> AVANCER : rotation terminée
```

| État | Actions des moteurs | Sortie de l'état |
|---|---|---|
| AVANCER | les deux roues en avant | `distance < 15 cm` |
| RECULER | les deux roues en arrière, environ 500 ms | durée écoulée |
| TOURNER | une roue en avant, l'autre en arrière, durée aléatoire | rotation terminée |

---

## Diapo 12 : Introduction à ROS

**Problème :** trois définitions (nœud, topic, service) mais aucun exemple concret.

**À ajouter :**

Un robot qui évite les obstacles, découpé en nœuds ROS :

```mermaid
flowchart LR
    N1["Nœud capteur_ultrason"] -- "publie" --> T1(["topic /distance"])
    T1 -- "s'abonne" --> N2["Nœud decision"]
    N2 -- "publie" --> T2(["topic /commande"])
    T2 -- "s'abonne" --> N3["Nœud moteurs"]
```

| | Topic | Service |
|---|---|---|
| Modèle | publication / abonnement (un à plusieurs) | requête / réponse (un à un) |
| Communication | **asynchrone** : l'émetteur n'attend pas | **synchrone** : l'appelant attend la réponse |
| Données | flux continu (mesures, commandes) | action ponctuelle (« prends une photo », « remets l'odométrie à zéro ») |
| Analogie | une radio : on diffuse, qui veut écoute | un appel téléphonique : on pose une question, on attend |

L'intérêt : chaque nœud est **indépendant** et remplaçable (on change le capteur sans toucher au nœud de décision).

Exemple minimal en ROS 2 (Python, indicatif : demande une installation de ROS 2, typiquement sur Raspberry Pi) :

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class CapteurUltrason(Node):
    def __init__(self):
        super().__init__('capteur_ultrason')
        self.pub = self.create_publisher(Float32, 'distance', 10)
        self.create_timer(0.1, self.publier)            # 10 fois par seconde

    def publier(self):
        msg = Float32()
        msg.data = 42.0                                 # valeur simulée, en cm
        self.pub.publish(msg)

class Decision(Node):
    def __init__(self):
        super().__init__('decision')
        self.create_subscription(Float32, 'distance', self.recevoir, 10)

    def recevoir(self, msg):
        if msg.data < 15.0:
            self.get_logger().info('Obstacle : reculer')
```

ROS ne tourne pas sur un Arduino Uno (ressources trop limitées) : on le réserve au Raspberry Pi ou à un PC.

---

## Diapo 13 : Algorithme de suivi de ligne

**Problème :** pseudocode sans explication ni table de vérité, et la logique n'est pas précisée.

**À ajouter :**

| Capteur gauche | Capteur droit | Interprétation | Action |
|---|---|---|---|
| LIGNE | LIGNE | la ligne est sous les deux capteurs : le robot est bien centré | `avancer()` |
| LIGNE | FOND | la ligne est à gauche | `tourner_gauche()` |
| FOND | LIGNE | la ligne est à droite | `tourner_droite()` |
| FOND | FOND | la ligne est perdue | `arreter()` |

**Hypothèse de cette table :** la ligne est **plus large** que l'écartement des deux capteurs (les deux « voient » la ligne quand le robot est centré). Avec une ligne **étroite** placée entre les capteurs, c'est l'inverse : `FOND/FOND` signifie « centré » et il faut avancer.

**Type de boucle :** c'est une **boucle fermée** : les capteurs mesurent la position par rapport à la ligne et le programme corrige à chaque cycle (voir chapitre 1, § 1.4).

**Code Arduino** (les fonctions de moteur sont celles du chapitre 5) :

```cpp
const int IR_G = 11, IR_D = 12;
const int LIGNE = LOW;      // selon le module, la ligne donne LOW ou HIGH : à tester au moniteur série

void setup() {
  pinMode(IR_G, INPUT);
  pinMode(IR_D, INPUT);
  initMoteurs();
}

void loop() {
  bool g = (digitalRead(IR_G) == LIGNE);
  bool d = (digitalRead(IR_D) == LIGNE);
  if (g && d)       avancer();
  else if (g && !d) tournerGauche();
  else if (!g && d) tournerDroite();
  else              arreter();
}
```

**Amélioration (lien avec la FSM) :** quand la ligne est perdue, au lieu de s'arrêter, le robot peut **continuer à tourner du côté où il l'a vue en dernier**. Cela demande une variable `dernierSens` mise à jour à chaque virage : c'est un état mémorisé, comme dans la machine à états de la diapo 11.

---

## Auto-test (avec réponses)

1. À quoi correspondent `setup()` et `loop()` dans le pseudocode ? `initialiser()` et le `tant que vrai`.
2. Dans la FSM de la LED, pourquoi faut-il la variable `precedent` ? Parce que `Batt High` ramène à l'état **d'avant** (OFF ou ON), qui dépend de l'histoire.
3. Quelle est la différence entre un topic et un service ROS ? Le topic est un flux asynchrone, le service une requête avec une réponse attendue.
