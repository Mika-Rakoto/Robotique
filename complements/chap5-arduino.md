# Chapitre 5 : Réalisation pratique sur Arduino (compléments)

Source : `Automatisme - Chap. 5.pdf` (14 diapos). Les diapos 1 et 2 sont la page de titre et le sommaire. Les sketches complets sont dans `arduino/` (un dossier par sketch, même nom que le `.ino`) :

| Sketch | Diapos |
|---|---|
| `arduino/led_clignotante/` | 9-10 |
| `arduino/hc_sr04/` | 11-12 |
| `arduino/servo_balayage/` | 13 |
| `arduino/mini_projet_robot/` | 14 |

> **Brochage de référence du mini-projet** (repris dans le chapitre 4) : L298N `ENA=5, IN1=2, IN2=4, ENB=6, IN3=7, IN4=8` ; HC-SR04 `TRIG=9, ECHO=10` ; capteurs infrarouges de ligne `11` et `12`.

---

## Diapo 3 : Architecture d'un microcontrôleur

**Problème :** le schéma est donné sans explication, et une étiquette est fausse.

**Correction :** les deux bus du schéma sont étiquetés « Bus de données ». Le bus du haut relie le processeur aux mémoires et celui du bas aux périphériques : dans la réalité il y a un **bus d'adresses** (qui dit *où* lire ou écrire) et un **bus de données** (qui transporte la valeur). La deuxième étiquette devrait être « Bus d'adresses » (à vérifier avec l'enseignant).

**Correction :** le schéma range l'EEPROM avec la mémoire de programme. Sur l'ATmega328, le programme est dans la **Flash** ; l'**EEPROM** est une mémoire de **données** non volatile (elle garde sa valeur sans courant).

**À ajouter :**

Un microcontrôleur est un **ordinateur complet sur une seule puce** : processeur, mémoires et entrées/sorties au même endroit. Rôle de chaque bloc du schéma :

| Bloc | Rôle | Sur l'ATmega328 |
|---|---|---|
| Unité centrale (CPU) | exécute les instructions une par une | cœur AVR 8 bits |
| Mémoire de programme | contient le programme, conservé hors tension | Flash, 32 ko |
| Mémoire de données (SRAM) | contient les variables pendant l'exécution, **effacée** à la coupure | 2 ko |
| EEPROM | petites données à garder hors tension (réglages, compteurs) | 1 ko |
| Horloge interne et oscillateur | cadence chaque opération | quartz externe de 16 MHz sur l'Uno |
| Contrôleur d'interruptions (IRQ) | interrompt le programme quand un événement survient (bouton, fin de minuterie) | oui |
| Ports d'entrée/sortie (I/O) | lisent les capteurs et commandent les actionneurs | ports B, C et D |

**À retenir :** programme et données sont dans **deux mémoires séparées** (architecture de Harvard). Un programme de 20 ko tient dans les 32 ko de Flash, mais ses variables doivent tenir dans **2 ko** de SRAM : c'est la vraie limite sur un Arduino Uno.

---

## Diapo 4 : Diagramme bloc de l'ATmega328

**Problème :** schéma tourné et illisible (texte minuscule).

**À ajouter :** lecture du schéma, bloc par bloc (les noms sont ceux de la fiche technique) :

| Bloc du schéma | Rôle |
|---|---|
| AVR CPU | processeur 8 bits |
| Flash / Program Logic | mémoire de programme et son décodage |
| SRAM, EEPROM | mémoires de données |
| Port B (8 broches), Port C (7), Port D (8) | les 23 broches d'entrée/sortie, groupées par ports |
| 8-bit T/C 0, 16-bit T/C 1, 8-bit T/C 2 | **temporisateurs/compteurs** (*timers*) : mesure du temps, génération du signal **PWM** |
| A/D Conv | convertisseur analogique/numérique 10 bits (`analogRead`, valeurs 0 à 1023) |
| Analog Comp | comparateur analogique (compare deux tensions) |
| Internal Bandgap | tension de référence interne stable (environ 1,1 V) |
| USART | liaison série (`Serial`) |
| SPI, TWI | bus de communication avec des composants : SPI à 4 fils, TWI = I2C à 2 fils |
| Watchdog Timer | minuterie de sécurité : redémarre la puce si le programme se fige |
| Oscillator / Clock Generation | génération de l'horloge |
| Power Supervision (POR/BOD) et RESET | démarrage propre et surveillance de la tension |
| debugWIRE | interface de débogage |

**Lien avec l'Arduino :** `Serial` utilise l'USART, `analogRead` le convertisseur A/D, `analogWrite` les temporisateurs (PWM), `Servo` le temporisateur 1, `millis()` et `delay()` le temporisateur 0.

---

## Diapo 5 : Présentation de la carte Arduino Uno

**Problème :** les zones rouges numérotées de 1 à 5 n'ont pas de légende, et le schéma de droite est en anglais.

**À ajouter :**

| N° | Zone sur la photo | Rôle |
|---|---|---|
| 1 | puce ATmega328P (boîtier DIP 28 broches) | le microcontrôleur |
| 2 | rangée du haut « DIGITAL (PWM~) » | broches numériques 0 à 13, GND et AREF |
| 3 | rangée du bas à droite, « ANALOG IN » | entrées analogiques A0 à A5 |
| 4 | connecteur USB-B | programmation, communication série, alimentation 5 V |
| 5 | prise jack | alimentation externe, 7 à 12 V |

Correspondance avec le schéma de droite : *Processor* = 1, *Expansion Connectors* = 2 et 3, *USB Serial Port* = 4, *Power Supply* = 5.

Autres éléments à connaître : le **quartz 16 MHz** (près de l'USB), le **bouton RESET**, la **LED « L »** reliée à la broche 13, les LED **TX/RX** (activité série), le **régulateur de tension** (convertit l'entrée 7-12 V en 5 V), et une petite puce (ATmega16U2) qui traduit l'USB en liaison série.

**Broches spéciales de l'Uno :**

| Broche | Fonction particulière |
|---|---|
| 0 (RX), 1 (TX) | liaison série : **à éviter** pendant le téléversement et l'usage du moniteur série |
| 2, 3 | interruptions externes |
| 3, 5, 6, 9, 10, 11 (marquées `~`) | sorties **PWM** (`analogWrite`) |
| 10, 11, 12, 13 | bus SPI (SS, MOSI, MISO, SCK) |
| A4, A5 | bus I2C (SDA, SCL) |
| 13 | LED intégrée (`LED_BUILTIN`) |

Un nom de broche est donc **numérique** (`13`) ou **analogique** (`A0`) ; les broches A0 à A5 peuvent aussi servir de sorties numériques.

---

## Diapo 6 : Caractéristiques générales de l'Arduino Uno

**Problème :** le tableau est correct mais sans explication ni unités de comparaison.

**À ajouter :**

| Ligne du tableau | Ce que cela veut dire |
|---|---|
| Flash 32 ko | taille maximale du programme (environ 0,5 ko est pris par le *bootloader*, programme qui reçoit le téléversement) |
| SRAM 2 ko | mémoire des variables : on ne peut pas y stocker une image ni de gros tableaux |
| EEPROM 1 ko | données conservées hors tension |
| 16 MHz | 16 millions de cycles d'horloge par seconde (1 cycle = 62,5 ns) |
| Alimentation 7-12 V ou USB | conseillé 7 à 12 V sur la prise jack ; l'USB fournit 5 V |
| E/S numériques : 14 dont 6 PWM | broches 0 à 13, dont 3, 5, 6, 9, 10, 11 en PWM |
| E/S analogiques : 6 | A0 à A5, résolution 10 bits : 5 V sont codés de 0 à 1023, soit environ 4,9 mV par pas |
| 40 mA par sortie | **maximum absolu** : à ne pas atteindre. Une valeur de 20 mA est conseillée, avec environ 200 mA pour l'ensemble des broches |

**À retenir :** une broche d'Arduino **ne peut pas alimenter un moteur** (il faut un driver, voir diapo 14) et un moteur ne se branche jamais directement sur une broche.

---

## Diapo 7 : Famille Arduino

**Problème :** légendes douteuses.

**Correction :** la photo en haut à droite est légendée « Arduino Uno » alors que c'est la carte **Arduino Esplora** (le mot ESPLORA est écrit sur la carte). Les deux « Arduino Uno » de la diapo sont donc deux cartes différentes. La carte « Arduino V2 » n'est pas une appellation officielle : c'est une petite carte vendue en kit (puce, supports, barrettes de broches séparés) dont le modèle exact est à vérifier.

**À ajouter :**

| Carte | Microcontrôleur | Particularité | Usage typique |
|---|---|---|---|
| Uno | ATmega328P | carte de référence du cours | apprentissage, prototypes |
| Mega | ATmega2560 | 54 E/S numériques (dont 15 PWM), 16 entrées analogiques, 256 ko de Flash, 8 ko de SRAM | projets avec beaucoup de capteurs et de moteurs |
| Esplora | ATmega32U4 | joystick, boutons, buzzer, capteurs **intégrés**, sans câblage | manette de jeu, démonstrations (arrêtée) |
| Nano | ATmega328 | même puce que l'Uno en 18 × 45 mm, 8 entrées analogiques | robots et projets compacts |
| LilyPad | ATmega328 | ronde, **cousable** sur tissu, basse tension | vêtements connectés |

**À retenir :** pour ce cours, tout ce qui est écrit pour l'Uno fonctionne tel quel sur la Nano (même puce). Avant de porter un programme sur une autre carte, vérifier **les numéros de broches PWM et la tension de fonctionnement** (5 V ou 3,3 V).

---

## Diapo 8 : IDE et structure d'un programme

**Problème :** la capture de l'IDE n'est pas expliquée.

**À ajouter :**

**Éléments de l'IDE Arduino** (capture : barre du haut) :

| Élément | Rôle |
|---|---|
| ✓ (Verify) | compile le programme, signale les erreurs, sans l'envoyer |
| → (Upload) | compile puis **téléverse** le programme dans la carte |
| Liste « Arduino Uno » | choix de la carte et du port (ici COM3) : à régler **avant** le premier téléversement |
| Loupe en haut à droite | **moniteur série** : affiche ce que le programme envoie avec `Serial.print` |
| Zone du bas | messages de compilation et erreurs |

**Structure minimale :**

```cpp
// 1. Déclarations globales : constantes, variables, bibliothèques
const int LED = 13;

void setup() {      // 2. exécutée UNE SEULE FOIS au démarrage (ou au reset)
  pinMode(LED, OUTPUT);
}

void loop() {       // 3. exécutée EN BOUCLE, indéfiniment
  digitalWrite(LED, HIGH);
}
```

Il n'y a pas de `main()` visible : l'IDE en ajoute un qui appelle `setup()` une fois, puis `loop()` sans fin. C'est exactement la boucle *initialiser / tant que vrai* du chapitre 4, diapo 10.

**Fonctions à connaître pour la suite :**

| Fonction | Effet |
|---|---|
| `pinMode(broche, OUTPUT ou INPUT)` | configure une broche en sortie ou en entrée |
| `digitalWrite(broche, HIGH ou LOW)` | met la broche à 5 V ou à 0 V |
| `digitalRead(broche)` | lit l'état d'une broche (HIGH ou LOW) |
| `analogRead(broche)` | lit une tension de 0 à 5 V, renvoie 0 à 1023 |
| `analogWrite(broche, 0..255)` | signal PWM sur une broche `~` (0 = arrêt, 255 = toujours à 5 V) |
| `delay(ms)` / `delayMicroseconds(µs)` | attend en bloquant le programme |
| `millis()` | millisecondes écoulées depuis le démarrage (sans bloquer) |
| `Serial.begin(9600)`, `Serial.print`, `Serial.println` | communication série avec le moniteur |

**Erreurs fréquentes :** oublier le `;`, mauvaise casse (`digitalwrite` au lieu de `digitalWrite`), carte ou port non sélectionné, moniteur série réglé sur une autre vitesse que `Serial.begin`.

---

## Diapo 9 : Exemple 1, clignotement d'une LED (la LED)

**Problème :** schéma de l'intérieur d'une LED légendé en anglais, sans explication.

**À ajouter :**

| Légende anglaise | Français |
|---|---|
| Epoxy lens/case | lentille/boîtier en résine époxy |
| Wire bond | fil de liaison |
| Reflective cavity | cuvette réfléchissante |
| Semiconductor die | puce semi-conductrice (la partie qui émet la lumière) |
| Anvil, Post, Leadframe | électrodes et cadre des pattes |
| Flat spot | méplat, côté plat du boîtier |
| Anode (+) / Cathode (−) | pattes de la LED |

**Sens de branchement :** une LED est une **diode** : elle laisse passer le courant **dans un seul sens**, de l'**anode** vers la **cathode**.

- **Anode (+)** : patte la **plus longue**.
- **Cathode (−)** : patte la plus **courte**, côté du **méplat** du boîtier.
- Symbole : un triangle (sens du courant) et une barre (cathode), avec deux flèches pour la lumière émise.

Branchée à l'envers, la LED ne s'allume pas. Avec une résistance en série et 5 V, elle ne s'abîme en général pas, mais ce n'est pas garanti : vérifier le sens avant de brancher.

---

## Diapo 10 : Exemple 1, câblage et code

**Problème :** le schéma montre `R1 = 330 Ω` sans dire pourquoi, et le code n'est pas expliqué.

**À ajouter :**

**Pourquoi une résistance ?** Une LED n'est pas limitée par elle-même : si on la relie directement à 5 V, le courant monte jusqu'à ce que la LED ou la broche soit détruite. La résistance fixe le courant :

```
R = (Valim − Vf) / I
```

Avec `Valim = 5 V`, `Vf` la tension aux bornes de la LED (rouge environ 2 V, bleue ou blanche environ 3,2 V) et `I` le courant voulu (environ 10 mA) :

| LED | Vf | R calculée | R = 330 Ω donne |
|---|---|---|---|
| rouge | 2,0 V | (5 − 2,0) / 0,010 = **300 Ω** | 3,0 / 330 = **9,1 mA** |
| bleue / blanche | 3,2 V | (5 − 3,2) / 0,010 = **180 Ω** | 1,8 / 330 = **5,5 mA** (plus faible, mais visible) |

On choisit la valeur normalisée **la plus proche, par excès** : 330 Ω convient à toutes les LED usuelles. Le courant reste bien en dessous de la limite de 20 mA conseillée par broche. La résistance chauffe très peu (I²R = 27 mW).

**Câblage (D13 → R1 → LED → GND) :**

```mermaid
flowchart LR
    D13["Broche D13"] --> R1["R1 = 330 Ω"] --> A["Anode (patte longue)"]
    A --> LED(("LED")) --> K["Cathode (patte courte)"] --> GND["GND"]
```

L'ordre résistance/LED n'a pas d'importance. Sur une plaque d'essai : un fil de D13 vers la résistance, la résistance vers la patte longue, la patte courte vers GND.

**Code, ligne par ligne :**

| Ligne | Effet |
|---|---|
| `pinMode(13, OUTPUT)` | broche 13 en sortie, dans `setup()`, exécutée une fois |
| `digitalWrite(13, HIGH)` | 5 V sur la broche : le courant passe, la LED s'allume |
| `delay(500)` | attend 500 ms |
| `digitalWrite(13, LOW)` | 0 V : la LED s'éteint |

Durée d'un cycle : 500 + 500 = 1000 ms, soit **1 Hz** (1 clignotement par seconde). Le sketch complet, avec des constantes nommées, est dans `arduino/led_clignotante/led_clignotante.ino`.

**Remarque :** la carte a déjà une LED intégrée sur la broche 13 : le programme clignote même sans câblage. `delay()` **bloque** le programme (rien d'autre ne s'exécute pendant l'attente) ; pour faire deux choses à la fois, on utilise `millis()` comme dans la machine à états du chapitre 4.

---

## Diapo 11 : Exemple 2, principe du HC-SR04

**Problème :** le capteur est présenté sans broches ni principe de mesure.

**À ajouter :**

**Broches du HC-SR04 :** `VCC` (5 V), `TRIG` (déclenchement, entrée), `ECHO` (écho, sortie), `GND`.

**Caractéristiques typiques :** alimentation 5 V, consommation environ 15 mA, portée de **2 cm à 400 cm**, résolution environ 0,3 cm, angle de mesure environ 15°, fréquence ultrasonore **40 kHz** (valeurs typiques : à confirmer sur la fiche technique du module).

**Principe (voir le schéma de la diapo) :**

1. L'Arduino envoie une impulsion de **10 µs** sur `TRIG`.
2. Le module émet une rafale de 8 impulsions ultrasonores à 40 kHz.
3. Le son rebondit sur l'obstacle et revient.
4. Le module met `ECHO` à **HIGH** pendant toute la durée de l'aller-retour.
5. L'Arduino mesure cette durée et la convertit en distance.

**Câblage :**

| HC-SR04 | Arduino Uno |
|---|---|
| VCC | 5V |
| GND | GND |
| TRIG | D9 |
| ECHO | D10 |

Sur une carte 3,3 V (Raspberry Pi, chapitre 6), il faut abaisser la tension de `ECHO` avec un diviseur de tension : ici l'Uno est en 5 V, on peut brancher directement.

---

## Diapo 12 : Exemple 2, calcul de la distance

**Problème :** le code est donné sans expliquer la formule ni les cas d'erreur.

**À ajouter :**

**Établir la formule.** La vitesse du son dans l'air à 20 °C est d'environ **343 m/s**, soit **0,0343 cm/µs**. Pendant la mesure, le son fait un **aller-retour** : la distance est donc la moitié du chemin parcouru.

```
distance (cm) = durée (µs) × 0,0343 / 2   ≈   durée (µs) / 58
```

**Exemples chiffrés :**

| Durée de `ECHO` | Calcul | Distance |
|---|---|---|
| 1166 µs | 1166 × 0,0343 / 2 | **20,0 cm** |
| 875 µs | 875 × 0,0343 / 2 | **15,0 cm** (le seuil du mini-projet) |
| 23 324 µs | 23 324 × 0,0343 / 2 | **400 cm** (portée maximale) |

**Lecture du code :**

| Ligne | Rôle |
|---|---|
| `digitalWrite(trigPin, LOW)` puis `delayMicroseconds(2)` | met `TRIG` dans un état propre |
| `digitalWrite(trigPin, HIGH)` puis `delayMicroseconds(10)` | l'impulsion de déclenchement de 10 µs |
| `pulseIn(echoPin, HIGH)` | attend que `ECHO` passe à HIGH et renvoie en µs la durée pendant laquelle il y reste |
| `duree * 0.0343 / 2` | conversion en cm |
| `delay(200)` | une mesure toutes les 200 ms (le capteur demande au moins 60 ms) |

**Complément : cas sans écho.** Si rien ne renvoie le son (obstacle trop loin, trop incliné ou absorbant), `pulseIn` attend 1 s puis renvoie **0**. Le programme afficherait alors « Distance : 0 cm », comme si un obstacle touchait le capteur : un robot s'arrêterait à tort. Le sketch `arduino/hc_sr04/hc_sr04.ino` ajoute un **délai maximal** de 30 ms (environ 5 m) et traite la valeur 0 comme « hors portée ».

**Précision :** la vitesse du son dépend de la température (environ 331 + 0,6 × T m/s, avec T en °C). À 30 °C, la mesure à 343 m/s est trop faible d'environ 2 % : négligeable pour un robot.

---

## Diapo 13 : Exemple 3, commande d'un servo-moteur

**Problème :** pas de câblage, et le commentaire « broche PWM » est imprécis.

**Correction :** la bibliothèque `Servo` fabrique elle-même le signal avec un temporisateur : le servo peut être branché sur **n'importe quelle broche numérique**, pas seulement une broche PWM. En revanche, sur l'Uno, utiliser `Servo` **désactive `analogWrite()` sur les broches 9 et 10**, qu'un servo y soit branché ou non.

**À ajouter :**

**Câblage d'un micro-servo (type SG90, trois fils) :**

| Fil du servo | Couleur courante | Arduino |
|---|---|---|
| Masse | marron ou noir | GND |
| Alimentation | rouge | 5V |
| Signal | orange ou jaune | D9 |

**Commande :** le servo reçoit un signal périodique de **20 ms** (50 Hz) dont la **largeur de l'impulsion** donne l'angle :

| Impulsion | Position |
|---|---|
| environ 1 ms | 0° |
| environ 1,5 ms | 90° |
| environ 2 ms | 180° |

(la bibliothèque `Servo` utilise par défaut 544 µs à 2400 µs ; valeurs exactes à confirmer sur la fiche du servo).

**Lecture du code :** `Servo monServo` crée l'objet, `monServo.attach(9)` l'associe à la broche 9, `monServo.write(angle)` demande un angle de 0 à 180. Le `delay(1000)` laisse au servo le temps d'**arriver** : il ne renvoie aucun signal de fin de mouvement.

**Attention au courant :** un micro-servo consomme de l'ordre de 100 à 250 mA en mouvement et nettement plus s'il est bloqué (valeurs typiques). Un seul petit servo peut s'alimenter par le 5 V de l'Arduino ; au-delà, il faut une alimentation externe **dont la masse est reliée à la masse de l'Arduino**.

Le sketch `arduino/servo_balayage/servo_balayage.ino` ajoute un **balayage progressif** (de 0° à 180° par pas de 1°) pour montrer un mouvement continu.

---

## Diapo 14 : Mini-projet, robot évitant les obstacles

**Problème :** il n'y a que le cahier des charges : ni câblage du L298N, ni algorithme, ni code.

**À ajouter :**

### 1. Rôle du driver L298N

Une broche de l'Arduino fournit au plus 40 mA, tandis qu'un moteur demande plusieurs centaines de mA. Le **L298N** est un double pont en H : il reçoit des ordres de faible puissance de l'Arduino et commute le courant de la batterie vers les moteurs.

| Entrée | Rôle |
|---|---|
| `ENA`, `ENB` | active le moteur A ou B ; reliée à une broche PWM, elle règle la **vitesse** |
| `IN1`/`IN2` (moteur A), `IN3`/`IN4` (moteur B) | fixent le **sens** |

**Table de vérité d'un pont** (avec `EN` actif) :

| IN_A | IN_B | Résultat |
|---|---|---|
| HIGH | LOW | avant |
| LOW | HIGH | arrière |
| LOW | LOW | arrêt (freinage) |
| HIGH | HIGH | arrêt (freinage) |

(Avec `EN` à LOW, le moteur tourne librement, sans freinage.)

### 2. Câblage

| Module | Arduino / autre |
|---|---|
| ENA | D5 |
| IN1, IN2 | D2, D4 |
| ENB | D6 |
| IN3, IN4 | D7, D8 |
| Sorties OUT1, OUT2 | moteur **gauche** |
| Sorties OUT3, OUT4 | moteur **droit** |
| Borne +12V (alimentation moteurs) | **+** de la batterie |
| GND du L298N | **−** de la batterie **et** GND de l'Arduino (masse commune obligatoire) |
| HC-SR04 | VCC → 5V, GND → GND, TRIG → D9, ECHO → D10 |

```mermaid
flowchart LR
    BAT["Batterie 7 à 12 V"] -- "+" --> L["L298N"]
    BAT -- "−" --> GND(("GND commun"))
    L --- GND
    ARD["Arduino Uno"] --- GND
    ARD -- "D5, D2, D4, D6, D7, D8" --> L
    L -- "OUT1/OUT2" --> MG["Moteur gauche"]
    L -- "OUT3/OUT4" --> MD["Moteur droit"]
    ARD -- "D9, D10, 5V" --> US["HC-SR04"]
```

**Points d'attention :**

- **Cavaliers ENA/ENB** : à **retirer** pour commander la vitesse en PWM par D5 et D6. Laissés en place, les moteurs tournent toujours à pleine vitesse.
- **Alimentation :** le L298N perd environ 2 V (valeur typique, à vérifier selon le module). Avec une batterie de 7,4 V, les moteurs reçoivent environ 5 V. Le régulateur 5 V du module demande au moins 7 V environ : avec 4 piles de 1,5 V (6 V), la sortie 5 V devient instable.
- **Alimenter l'Arduino :** soit par le 5 V du L298N (cavalier 5V-EN en place, batterie jusqu'à 12 V), soit par sa prise jack. **Pas les deux à la fois**, et jamais l'USB en même temps que le 5 V du L298N : débrancher le fil 5 V pendant la programmation.
- **Sens des roues :** si une roue tourne à l'envers, inverser les deux fils de ce moteur sur le L298N.

### 3. Algorithme (machine à états, chapitre 4 diapo 11)

```mermaid
stateDiagram-v2
    [*] --> AVANCER
    AVANCER --> RECULER : distance < 15 cm
    RECULER --> TOURNER : 500 ms écoulées
    TOURNER --> AVANCER : durée aléatoire écoulée
```

| État | Action | Sortie de l'état |
|---|---|---|
| AVANCER | `avancer()`, mesure de distance toutes les 60 ms | `distance < 15` |
| RECULER | `reculer()` | 500 ms écoulées |
| TOURNER | pivote à gauche ou à droite (tiré au hasard) | durée aléatoire entre 300 et 900 ms |

La durée aléatoire donne l'« angle aléatoire » du cahier des charges. Pour obtenir un angle précis, **mesurer** à l'essai l'angle obtenu en 1 s et en déduire la durée. Le programme ne bloque jamais avec `delay()` : il compare `millis()` à l'instant d'entrée dans l'état, pour continuer à lire le capteur.

### 4. Code

Le code complet est dans `arduino/mini_projet_robot/mini_projet_robot.ino`. Il définit les fonctions utilisées au chapitre 4 : `initMoteurs()`, `avancer()`, `reculer()`, `tournerGauche()`, `tournerDroite()`, `arreter()`. Extrait :

```cpp
void moteurGauche(int sens) {          // sens : 1 avant, -1 arrière, 0 arrêt
  digitalWrite(IN1, sens > 0);
  digitalWrite(IN2, sens < 0);
  analogWrite(ENA, sens == 0 ? 0 : VITESSE);
}

void avancer()       { moteurGauche( 1); moteurDroit( 1); }
void reculer()       { moteurGauche(-1); moteurDroit(-1); }
void tournerGauche() { moteurGauche(-1); moteurDroit( 1); }   // pivot sur place
void tournerDroite() { moteurGauche( 1); moteurDroit(-1); }   // pivot sur place
```

**Mise au point conseillée :**

1. Tester d'abord le capteur seul (`arduino/hc_sr04`).
2. Roues **en l'air** : vérifier que `avancer()` fait tourner les deux roues vers l'avant.
3. Régler `VITESSE` (les moteurs ne démarrent souvent pas en dessous de 100 environ, valeur à tester).
4. Puis poser le robot au sol.

Le suivi de ligne du chapitre 4 réutilise exactement ces fonctions.

---

## Auto-test (avec réponses)

1. Combien d'octets de variables peut-on utiliser sur un Uno ? **2 ko** de SRAM, pas les 32 ko de la Flash.
2. Quelle résistance pour une LED rouge (2 V) à 10 mA sur 5 V ? `(5 − 2) / 0,010 = 300 Ω`, on prend **330 Ω**.
3. Le HC-SR04 renvoie une impulsion `ECHO` de 580 µs. Quelle distance ? `580 × 0,0343 / 2 ≈ 9,95 cm`, soit environ **10 cm**.
4. Pourquoi ne pas brancher un moteur directement sur une broche ? Elle fournit au plus 40 mA (conseillé 20) : il faut un **driver**.
5. Que se passe-t-il si les cavaliers ENA/ENB restent en place ? Les moteurs tournent à pleine vitesse, `analogWrite` n'a pas d'effet.
