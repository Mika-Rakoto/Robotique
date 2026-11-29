# Chapitre 6 : Réalisation pratique sur Raspberry Pi (compléments)

Source : `Automatisme - Chap. 6 et 7.pdf`. Les diapos **1 à 12** concernent le Raspberry Pi (1 : titre, 3 et 12 : sommaires). Les diapos 13 et 14 sont du chapitre 7 (voir `complements/chap7-nouvelles-approches.md`).

Scripts associés dans `raspberry/` et `arduino/` :

| Fichier | Diapo ou section |
|---|---|
| `raspberry/led_clignotante.py` | 10 |
| `raspberry/bouton_led.py` | 11 |
| `raspberry/camera_opencv.py`, `raspberry/detection_couleur.py` | exemple 3 (absent des diapos) |
| `raspberry/robot_web/app.py` + `arduino/esclave_serie/esclave_serie.ino` | mini-projet (absent des diapos) |

---

## Diapo 2 : doublon

**Problème :** doublon. C'est la diapo du mini-projet « robot évitant les obstacles » du chapitre 5. Elle peut être supprimée ici.

---

## Diapo 4 : Présentation du Raspberry Pi

**Problème :** le texte parle de « Raspbian » et les deux captures (bureau, poste de travail) ne sont pas expliquées.

**Correction :** « Raspbian » est l'ancien nom. Le système s'appelle **Raspberry Pi OS** depuis 2020 ; c'est une distribution Linux (basée sur Debian).

**À ajouter :** les images montrent ce que l'on obtient : une **carte seule** (en haut), le **bureau graphique** de Raspberry Pi OS (à gauche) et un **poste complet** (à droite) : carte + écran + clavier + souris + alimentation, comme un petit ordinateur. Le système et les fichiers sont sur une **carte micro-SD**, pas dans une mémoire interne comme sur l'Arduino.

Conséquence pratique : on doit **arrêter proprement** le Raspberry Pi (`sudo shutdown now`, ou menu « Arrêter ») avant de couper le courant, sinon la carte SD peut être corrompue. Un Arduino, lui, peut être débranché à tout moment.

---

## Diapo 5 : Caractéristiques générales du Raspberry Pi

**Problème :** texte minuscule, blanc sur fond sombre et en anglais. Ces caractéristiques sont celles du **Raspberry Pi 4 Model B** (pas de tous les modèles).

**À ajouter :** traduction et sens de chaque ligne.

| Ligne de la fiche | Traduction | Ce que cela veut dire |
|---|---|---|
| Broadcom BCM2711, quad-core Cortex-A72 (ARM v8) 64-bit, 1,8 GHz | processeur Broadcom BCM2711, 4 cœurs, 64 bits, 1,8 GHz | 4 programmes peuvent tourner réellement en parallèle ; 1,8 GHz contre 16 MHz sur l'Uno, soit environ 110 fois plus rapide en fréquence |
| 1, 2, 4 ou 8 Go LPDDR4-3200 SDRAM | mémoire vive selon le modèle | plus de 500 000 fois la SRAM de 2 ko de l'Uno (1 Go ≈ 1 000 000 ko) |
| Wi-Fi 2,4 et 5 GHz (802.11ac), Bluetooth 5.0 BLE | réseau sans fil | connexion à Internet, serveur web (voir le mini-projet) |
| Gigabit Ethernet | réseau filaire à 1 Gbit/s | |
| 2 ports USB 3.0, 2 ports USB 2.0 | | clavier, souris, caméra USB, Arduino |
| Connecteur GPIO standard 40 broches | | commande de LED, capteurs, moteurs (diapo 9) |
| 2 × micro-HDMI (jusqu'à 4K à 60 images/s) | sorties vidéo | deux écrans |
| Port d'affichage MIPI DSI 2 voies | écran à nappe | écran tactile dédié |
| Port caméra MIPI CSI 2 voies | caméra à nappe | module caméra Raspberry Pi |
| Prise audio stéréo 4 pôles + vidéo composite | | casque ou télé analogique |
| H.265 (décodage 4Kp60), H.264 (décodage 1080p60, encodage 1080p30), OpenGL ES 3.1, Vulkan 1.0 | accélération vidéo et 3D | lecture et compression vidéo sans surcharger le processeur |
| Emplacement micro-SD | | système et fichiers |
| 5 V par USB-C (minimum 3 A) ou par les broches GPIO (minimum 3 A) | alimentation | |
| Alimentation par Ethernet (PoE), avec un module PoE HAT séparé | | |
| Température de fonctionnement 0 à 50 °C ambiante | | |

*Note de bas de page de la diapo :* une alimentation de bonne qualité de 2,5 A peut suffire si les périphériques USB branchés consomment moins de 500 mA au total.

**À retenir :** le Raspberry Pi 5 (dernière carte de la diapo 8) a un processeur plus rapide (Cortex-A76) ; ces valeurs sont donc celles du modèle 4 uniquement.

---

## Diapo 6 : Présentation du Raspberry Pi (carte annotée)

**Problème :** les étiquettes de la carte annotée sont en anglais.

**À ajouter :**

| Étiquette | Français |
|---|---|
| 40 Pin General-purpose input/output Header | connecteur d'entrées/sorties à usage général, 40 broches (**GPIO**) |
| PoE HAT Header | broches pour le module d'alimentation par Ethernet |
| 2.4/5GHz Wireless, Bluetooth 5.0 | Wi-Fi et Bluetooth (antenne intégrée) |
| Micro SD Card Slot | emplacement de la carte micro-SD (au dos de la carte) |
| 2-lane MIPI DSI display port | prise de l'écran à nappe |
| USB-C Power Port 5V/3A | prise d'alimentation |
| 2 × micro HDMI ports (up to 4kp60) | deux sorties vidéo |
| 2-lane MIPI CSI camera port | prise de la caméra à nappe |
| 4-pole stereo audio | prise casque et vidéo composite |
| Gigabit Ethernet | prise réseau RJ45 |
| 2 × USB 3.0 (bleus), 2 × USB 2.0 (noirs) | prises USB |

---

## Diapo 7 : Arduino contre Raspberry Pi

**Problème :** le tableau est juste mais la ligne « Temps réel » n'est pas expliquée.

**À ajouter :**

**Pourquoi le Raspberry Pi est « non déterministe » :** sous Linux, des dizaines de programmes se partagent le processeur. Le système peut retarder un programme de quelques millisecondes sans prévenir. Sur un Arduino, un seul programme tourne et chaque instruction dure toujours le même nombre de cycles. Conséquences :

- Un signal précis (PWM d'un servo, impulsion de 10 µs du HC-SR04) est **fiable sur Arduino**, mais peut trembler sur Raspberry Pi.
- Un robot qui doit s'arrêter *immédiatement* devant un obstacle gagne à confier cette tâche à l'Arduino.

**La remarque orange de la diapo (approche hybride)** se représente ainsi :

```mermaid
flowchart LR
    subgraph HN["Haut niveau"]
        PI["Raspberry Pi : stratégie, vision, réseau"]
    end
    subgraph BN["Bas niveau"]
        ARD["Arduino : capteurs et moteurs en temps réel"]
    end
    PI -- "liaison série (USB / UART)" --> ARD
    ARD --> M["Moteurs, capteurs"]
```

C'est l'architecture du mini-projet de ce chapitre.

---

## Diapo 8 : Famille Raspberry Pi

**Problème :** onze cartes sont montrées sans aucune explication.

**À ajouter :** les cartes se classent par **génération** (valeurs courantes, années indicatives, à vérifier sur le site officiel) :

| Génération | Modèles de la diapo | Processeur | Remarques |
|---|---|---|---|
| Pi 1 (2012-2014) | 1 Model B+, 1 Model A+ | 1 cœur, 700 MHz | première génération ; le modèle A+ est plus petit, sans Ethernet |
| Pi 2 (2015) | 2 Model B | 4 cœurs, 900 MHz | |
| Pi 3 (2016-2018) | 3 Model B, 3 Model A+, 3 Model B+ | 4 cœurs, 64 bits, 1,2 à 1,4 GHz | **Wi-Fi et Bluetooth intégrés** |
| Pi 4 (2019) | 4 Model B | 4 cœurs, 1,5 à 1,8 GHz | USB 3.0, Gigabit Ethernet, micro-HDMI ; carte de la diapo 5 |
| Pi 5 (2023) | 5 | 4 cœurs plus rapides | la plus puissante |
| Pi Zero | Zero 1.3, Zero W, Zero 2 W | 1 cœur (Zero, Zero W), 4 cœurs (Zero 2 W) | **très petite carte**, W = *Wireless* (Wi-Fi) |

**Choisir :** un robot léger et peu coûteux : un Pi Zero 2 W. De la vision par ordinateur ou plusieurs programmes : un Pi 4 ou un Pi 5.

Dans tous les cas, le connecteur de 40 broches est le même depuis le modèle B+ : les exemples du chapitre fonctionnent sur la plupart des cartes.

---

## Diapo 9 : Les broches GPIO

**Problème :** le tableau des broches est trop petit pour être lu, et il contient une erreur.

**Correction :** la broche **28** est légendée « GPIO07 (SCL0) ». Il faut lire **GPIO1** (broche d'identification ID_SC). La mention « GPIO07 » figure déjà en broche 26 (SPI0_CE1_N).

**À ajouter :**

**Le tableau complet** (vue de dessus, broche 1 en haut à gauche près de la carte SD) :

| Broche | Nom | | Broche | Nom |
|---|---|---|---|---|
| 1 | 3,3 V | | 2 | 5 V |
| 3 | GPIO2 (SDA1, I2C) | | 4 | 5 V |
| 5 | GPIO3 (SCL1, I2C) | | 6 | GND |
| 7 | GPIO4 | | 8 | GPIO14 (TXD, UART) |
| 9 | GND | | 10 | GPIO15 (RXD, UART) |
| 11 | GPIO17 | | 12 | GPIO18 (PWM0) |
| 13 | GPIO27 | | 14 | GND |
| 15 | GPIO22 | | 16 | GPIO23 |
| 17 | 3,3 V | | 18 | GPIO24 |
| 19 | GPIO10 (SPI MOSI) | | 20 | GND |
| 21 | GPIO9 (SPI MISO) | | 22 | GPIO25 |
| 23 | GPIO11 (SPI SCLK) | | 24 | GPIO8 (SPI CE0) |
| 25 | GND | | 26 | GPIO7 (SPI CE1) |
| 27 | GPIO0 (ID_SD, réservé) | | 28 | GPIO1 (ID_SC, réservé) |
| 29 | GPIO5 | | 30 | GND |
| 31 | GPIO6 | | 32 | GPIO12 (PWM0) |
| 33 | GPIO13 (PWM1) | | 34 | GND |
| 35 | GPIO19 | | 36 | GPIO16 |
| 37 | GPIO26 | | 38 | GPIO20 |
| 39 | GND | | 40 | GPIO21 |

**Répartition des 40 broches :** 26 broches GPIO (GPIO2 à GPIO27), 4 broches d'alimentation (2 × 3,3 V et 2 × 5 V), 8 broches GND et 2 broches réservées à l'identification de cartes d'extension. Les broches 27 et 28 ne sont **pas à utiliser** pour des montages ordinaires.

**Deux numérotations, une même broche.** La numérotation **physique (BOARD)** compte de 1 à 40 le long du connecteur ; la numérotation **BCM** utilise le numéro du GPIO du processeur. Les deux lignes de la diapo désignent la **même** broche :

```python
led = LED("BOARD40")   # broche physique 40
led = LED(21)          # GPIO21 en BCM : c'est la broche physique 40 (voir le tableau)
```

Dans la suite, on utilise la numérotation **BCM**, qui est la valeur par défaut de gpiozero : `LED(17)` est la broche physique **11**.

**Précautions importantes (différentes de l'Arduino) :**

- Les broches GPIO fonctionnent en **3,3 V** et **ne supportent pas le 5 V**. Un signal de 5 V sur une broche peut détruire la carte.
- Le courant par broche est très faible : de l'ordre de 16 mA au maximum (valeur courante, à vérifier dans la documentation). Une LED se branche avec une résistance ; un moteur ne se branche **jamais** directement (il faut un driver).
- **Exemple : le HC-SR04 du chapitre 5.** Sa sortie `ECHO` est à 5 V. Il faut un **diviseur de tension** : `ECHO` → résistance de 1 kΩ → broche GPIO ; entre la broche GPIO et GND, une résistance de 2 kΩ. La tension reçue est `5 × 2 / (1 + 2) = 3,3 V`.
- Bibliothèques : `gpiozero` (simple, utilisée ici) et `RPi.GPIO` (plus bas niveau). Sur un Raspberry Pi 5, `RPi.GPIO` ne fonctionne pas telle quelle (à vérifier selon la version du système) : `gpiozero` convient.

---

## Diapo 10 : Exemple 1, clignotement d'une LED

**Problème :** pas de schéma de câblage, et le code n'est pas expliqué.

**À ajouter :**

**Câblage** (numérotation BCM) : `GPIO17` (broche 11) → résistance → anode (patte longue) de la LED ; cathode (patte courte) → `GND` (broche 9, juste à côté).

```mermaid
flowchart LR
    G["GPIO17 (broche 11)"] --> R["Résistance 330 Ω"] --> A["Anode (patte longue)"]
    A --> L(("LED")) --> K["Cathode (patte courte)"] --> GND["GND (broche 9)"]
```

**Valeur de la résistance.** La formule est la même qu'au chapitre 5 (`R = (Valim − Vf) / I`), mais avec **3,3 V** au lieu de 5 V :

| LED | Résistance | Courant |
|---|---|---|
| rouge (Vf ≈ 2 V) | 330 Ω | (3,3 − 2) / 330 = **3,9 mA** (visible) |
| rouge (Vf ≈ 2 V) | 220 Ω | (3,3 − 2) / 220 = **5,9 mA** (plus lumineux) |
| bleue ou blanche (Vf ≈ 3,2 V) | 330 Ω | (3,3 − 3,2) / 330 = 0,3 mA (**ne s'allume presque pas**) |

Utiliser donc une LED **rouge, jaune ou verte** avec le Raspberry Pi.

**Lecture du code :**

| Ligne | Rôle |
|---|---|
| `from gpiozero import LED` | importe la classe `LED` de la bibliothèque gpiozero |
| `from time import sleep` | importe la fonction d'attente |
| `led = LED(17)` | crée l'objet LED sur le GPIO17 et **configure la broche en sortie** (pas de `pinMode`) |
| `led.on()` | met la broche à 3,3 V : la LED s'allume |
| `sleep(0.5)` | attend 0,5 **seconde** |
| `led.off()` | met la broche à 0 V |
| `while True:` | boucle infinie (arrêt par Ctrl+C) |

**Comparaison avec l'Arduino (chapitre 5) :**

| Arduino (C) | Raspberry Pi (Python) |
|---|---|
| `pinMode(13, OUTPUT)` | `led = LED(17)` |
| `digitalWrite(13, HIGH)` | `led.on()` |
| `delay(500)` (**millisecondes**) | `sleep(0.5)` (**secondes**) |
| `loop()` répété par le système | `while True:` écrit par le programmeur |

Le script complet, avec arrêt propre au Ctrl+C, est dans `raspberry/led_clignotante.py`. Variante : `led.blink(on_time=0.5, off_time=0.5)` fait clignoter en tâche de fond.

---

## Diapo 11 : Exemple 2, lecture d'un bouton poussoir

**Problème :** pas de schéma de câblage, et le montage sans résistance n'est pas expliqué.

**À ajouter :**

**Câblage :** une patte du bouton sur `GPIO2` (broche 3), l'autre sur `GND` (broche 6). La LED reste branchée comme à la diapo 10 (GPIO17).

```mermaid
flowchart LR
    V["3,3 V"] --- PU["Résistance de rappel (pull-up)"] --- G2["GPIO2"]
    G2 --- B["Bouton"] --- GND["GND"]
```

**Pourquoi aucune résistance externe ?** Une broche d'entrée « en l'air » (non reliée) lit une valeur **aléatoire**. Une résistance de rappel vers 3,3 V (*pull-up*) lui impose l'état haut tant que rien ne se passe. Quand on appuie, le bouton relie la broche à GND : elle lit l'état bas. Le Raspberry Pi a cette résistance **intégrée** et gpiozero l'active par défaut. Les broches GPIO2 et GPIO3 ont en plus une résistance de rappel fixe sur la carte.

gpiozero traduit : **bouton appuyé = `is_pressed` vaut `True`**, même si la broche est physiquement à l'état bas.

**Lecture du code :**

| Ligne | Rôle |
|---|---|
| `bouton = Button(2)` | entrée avec résistance de rappel sur GPIO2 |
| `led = LED(17)` | sortie sur GPIO17 |
| `if bouton.is_pressed:` | vrai tant que le bouton est maintenu |
| `led.on()` / `led.off()` | allume ou éteint la LED |

**Défaut de la version de la diapo :** la boucle `while True` lit le bouton **des millions de fois par seconde** et occupe un cœur du processeur à 100 %. Deux corrections :

- ajouter `sleep(0.01)` dans la boucle, ou
- utiliser des **événements** : `bouton.when_pressed = led.on` et `bouton.when_released = led.off`, puis `pause()` pour attendre. C'est la version de `raspberry/bouton_led.py`.

Sur un bouton mécanique, les rebonds du contact peuvent donner plusieurs appuis. Pour compter des appuis, ajouter `Button(2, bounce_time=0.05)`.

---

## Exemple 3 : vision par caméra (absent des diapos, présent dans le support § 6.5)

**Problème :** l'exemple existe dans le support de cours mais n'est pas dans les diapos.

**À ajouter :** `raspberry/camera_opencv.py`.

| Ligne | Rôle |
|---|---|
| `cv2.VideoCapture(0)` | ouvre la première caméra |
| `camera.read()` | lit une image ; `ret` vaut `True` si la lecture a réussi |
| `cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)` | passe en **niveaux de gris** : un nombre de 0 (noir) à 255 (blanc) par pixel au lieu de trois. OpenCV range les couleurs dans l'ordre **BGR** (bleu, vert, rouge) et non RGB |
| `cv2.imshow(...)` | affiche l'image : il faut un écran (ou un bureau à distance) |
| `cv2.waitKey(1)` | attend 1 ms une touche ; **nécessaire** pour que la fenêtre se rafraîchisse. Renvoie le code de la touche ; ici « q » quitte |
| `camera.release()` | libère la caméra |

Une image est un **tableau** de pixels : une image de 640 × 480 en couleur compte 640 × 480 × 3 = 921 600 valeurs. Le Raspberry Pi peut la traiter, un Arduino Uno (2 ko de mémoire) ne le pourrait pas.

**Détecter une couleur** (prolongement, `raspberry/detection_couleur.py`) : on convertit l'image en **HSV** (teinte, saturation, valeur) car la teinte varie peu avec l'éclairage. Pour OpenCV, la teinte H va de 0 à 179 : valeurs indicatives, rouge 0 à 10 et 170 à 179, jaune 20 à 35, vert 40 à 80, bleu 100 à 130. `cv2.inRange` ne garde que les pixels de la plage ; le **centre de gravité** de ces pixels dit où est l'objet :

| Position du centre | Décision d'un robot |
|---|---|
| tiers gauche de l'image | tourner à gauche |
| tiers central | avancer |
| tiers droit | tourner à droite |
| aucun pixel détecté | s'arrêter ou chercher |

Le programme a été testé sur des images de synthèse (carré vert à gauche, au centre, à droite, image vide, carré rouge) : il renvoie `gauche`, `centre`, `droite`, `aucun`, `aucun`. Les bornes de couleur sont **à ajuster** sur la vraie caméra.

**Avec un module caméra à nappe (CSI)** : sous Raspberry Pi OS récent, utiliser la bibliothèque `Picamera2` plutôt que `cv2.VideoCapture` (à vérifier selon la version).

---

## Mini-projet : robot piloté à distance via un serveur web (absent des diapos, support § 6.7)

**Problème :** le cahier des charges est dans le support, mais pas dans les diapos, et il n'y a ni architecture, ni câblage, ni code.

**À ajouter :**

### 1. Architecture

```mermaid
flowchart LR
    NAV["Navigateur (téléphone ou PC)"] -- "HTTP" --> FL["Flask sur le Raspberry Pi"]
    CAM["Caméra"] --> FL
    FL -- "série USB : A R G D S" --> ARD["Arduino (esclave)"]
    ARD --> L["L298N"] --> M["Moteurs"]
    US["HC-SR04"] --> ARD
```

- **Raspberry Pi (haut niveau) :** sert la page web, diffuse la vidéo, transmet les ordres.
- **Arduino (bas niveau) :** commande les moteurs et garde le **temps réel** : il s'arrête de lui-même s'il ne reçoit plus d'ordre pendant 500 ms, ou s'il détecte un obstacle à moins de 15 cm en marche avant.

### 2. Matériel et câblage

| Élément | Branchement |
|---|---|
| Raspberry Pi ↔ Arduino | câble **USB** (USB-A du Pi vers USB-B de l'Uno) : il fournit aussi la liaison série et l'alimentation de l'Arduino |
| L298N, moteurs, HC-SR04 | **exactement comme au chapitre 5** (ENA=5, IN1=2, IN2=4, ENB=6, IN3=7, IN4=8 ; TRIG=9, ECHO=10) |
| Alimentation des moteurs | batterie sur le L298N, GND commun |
| Caméra | caméra USB sur le Raspberry Pi |

**Ne pas relier le 5 V du L298N à l'Arduino quand l'USB est branché** (deux alimentations sur la même ligne).

### 3. Protocole : un caractère par ordre

| Caractère | Action |
|---|---|
| `A` | avancer |
| `R` | reculer |
| `G` | tourner à gauche |
| `D` | tourner à droite |
| `S` | arrêter |

### 4. Programmes

- **Arduino :** `arduino/esclave_serie/esclave_serie.ino`. Il réutilise les fonctions du mini-projet du chapitre 5 (`avancer()`, `reculer()`, etc.), lit les caractères avec `Serial.read()` et ajoute les deux sécurités.
- **Raspberry Pi :** `raspberry/robot_web/app.py`, avec trois routes Flask :

| Route | Rôle |
|---|---|
| `/` | la page avec les boutons Avancer, Reculer, Gauche, Droite, Stop |
| `/video` | le flux de la caméra (MJPEG : une suite d'images JPEG que le navigateur affiche comme une vidéo) |
| `/cmd/<action>` (POST) | reçoit un ordre (`avancer`, `reculer`, `gauche`, `droite`, `stop`) et l'envoie à l'Arduino |

Tant qu'on **maintient** un bouton, la page renvoie l'ordre toutes les 200 ms ; au relâchement elle envoie `stop`. Si le téléphone perd le Wi-Fi, les ordres cessent et l'Arduino s'arrête après 500 ms : c'est la raison de la sécurité côté Arduino.

### 5. Installation et lancement (indicatif, à adapter à la version du système)

```bash
sudo apt install python3-flask python3-serial python3-opencv
sudo usermod -aG dialout $USER         # droit d'utiliser le port série (puis se reconnecter)
cd raspberry/robot_web
python3 app.py                         # puis ouvrir http://<adresse-du-Pi>:5000
```

Si l'Arduino est absent, le serveur démarre en **mode simulation** et affiche les ordres au lieu de les envoyer : utile pour tester la page.

**Test réalisé :** les routes ont été testées avec le client de test de Flask (page : 200 ; les cinq ordres : 204 ; un ordre inconnu : 400 ; un accès `GET` à une commande : 405 ; le flux `/video` répond en `multipart/x-mixed-replace`). Le câblage, la caméra et l'Arduino n'ont **pas** été testés sur du vrai matériel.

### 6. Mise au point conseillée

1. Tester l'Arduino seul : dans le moniteur série de l'IDE, envoyer `A` puis `S` (roues en l'air).
2. Tester `app.py` en mode simulation.
3. Brancher l'Arduino et tester les cinq boutons, **roues en l'air**.
4. Poser le robot au sol.

### 7. Sécurité

Cette page **n'a pas d'authentification** : n'importe quel appareil du réseau peut piloter le robot. À réserver à un réseau de confiance, jamais à un Wi-Fi public. Pour un vrai produit, il faudrait un mot de passe et un chiffrement (HTTPS).

### 8. Variante : sans Arduino

Le Raspberry Pi peut commander le L298N directement, avec la classe `Robot` de gpiozero :

```python
from gpiozero import Robot
robot = Robot(left=(17, 27), right=(22, 23))   # (avant, arrière) pour chaque moteur : IN1/IN2 et IN3/IN4
robot.forward(); robot.stop()
```

(non testé ; broches données à titre d'exemple). Les entrées du L298N acceptent un niveau haut de 3,3 V (à vérifier sur la fiche). On perd le temps réel de l'Arduino : le robot ne s'arrêtera pas aussi sûrement devant un obstacle.

---

## Auto-test (avec réponses)

1. Les deux lignes `LED("BOARD40")` et `LED(21)` désignent-elles la même broche ? **Oui** : la broche physique 40 est le GPIO21.
2. Peut-on brancher le `ECHO` à 5 V du HC-SR04 directement sur un GPIO ? **Non** : les GPIO sont en 3,3 V. Il faut un diviseur (1 kΩ et 2 kΩ, soit 3,3 V).
3. Pourquoi la LED bleue éclaire-t-elle à peine ? Sa tension de seuil (environ 3,2 V) ne laisse presque rien aux bornes de la résistance sous 3,3 V : `(3,3 − 3,2) / 330 ≈ 0,3 mA`.
4. Pourquoi l'Arduino coupe-t-il les moteurs sans ordre pendant 500 ms ? Pour que le robot s'arrête si le réseau ou le Raspberry Pi tombe en panne.
5. Pourquoi laisser l'Arduino gérer les moteurs ? Il est **déterministe** (temps réel) ; Linux sur le Raspberry Pi peut retarder un programme de quelques ms.
