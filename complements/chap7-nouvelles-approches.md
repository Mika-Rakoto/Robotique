# Chapitre 7 : Nouvelles approches en automatisme et robotique (compléments)

Source : `Automatisme - Chap. 6 et 7.pdf`, diapos 13 et 14 (la diapo 12 est un sommaire). Le support de cours (§ 7.1 à 7.7) contient le texte qui manque sur la diapo 13.

Deux petites simulations Python illustrent l'essaim et le jumeau numérique : `simulations/essaim_consensus.py` et `simulations/jumeau_numerique.py` (testées, résultats cités plus bas).

> **Idée directrice (support de cours) :** ces tendances ne remplacent pas les fondamentaux. Elles s'appuient toutes sur les mêmes briques : **capteurs, actionneurs, boucles de contrôle, programmation embarquée** (chapitres 1 à 6).

---

## Diapo 13 : Six tendances

**Problème :** six images avec un seul nom chacune, sans définition ni exemple. Voici ce que montre chaque image et ce qu'il faut en retenir.

### 1. L'IA embarquée (Edge AI et TinyML)

*Image : un robot de dessin animé avec un casque, devant un ordinateur.*

**Définition.** Exécuter un modèle d'intelligence artificielle (en général un réseau de neurones) **directement sur le robot** ou sur une petite carte, au lieu de l'envoyer à un serveur distant (le *cloud*). Le **TinyML** désigne le cas des **microcontrôleurs** aux très faibles ressources.

**Un réseau de neurones, c'est du calcul simple.** Un neurone calcule `sortie = f(w1·x1 + w2·x2 + … + b)` : des multiplications, une addition et une fonction de décision. Exemple chiffré : entrées `x = (0,8 ; 0,2)`, poids `w = (1,5 ; −2)`, biais `b = 0,1` donnent `1,5×0,8 + (−2)×0,2 + 0,1 = 0,9`. Si la fonction `f` répond « oui » quand le résultat est positif, la sortie est « oui ». Un réseau est un grand nombre de ces neurones.

**Chaîne de travail :**

```mermaid
flowchart LR
    D["Données des capteurs"] --> E["Entraînement sur un PC"] --> Q["Compression du modèle (quantification)"] --> C["Conversion en tableau C"] --> M["Exécution sur le microcontrôleur"]
```

Les **poids** sont appris sur un ordinateur ; seul le modèle déjà entraîné est copié sur la carte, après réduction de sa taille.

| Avantage | Limite |
|---|---|
| fonctionne **sans Internet** | modèles petits, donc moins précis |
| réponse rapide (pas d'aller-retour réseau) | peu de mémoire |
| les données (voix, image) **ne quittent pas** l'appareil | l'entraînement reste à faire ailleurs |
| faible consommation | |

**Lien avec les chapitres 5 et 6.** Un Arduino Uno (2 ko de SRAM) est trop petit pour un modèle utile. Il faut une carte plus grande (par exemple l'Arduino Nano 33 BLE Sense, de l'ordre de 256 ko de SRAM : valeur à vérifier) ou un Raspberry Pi, qui peut faire tourner des modèles plus gros avec une caméra (OpenCV, chapitre 6). Exemples : reconnaître un mot-clé vocal, un geste, un défaut sur un moteur.

### 2. Les cobots (robots collaboratifs)

*Image : une opératrice qui travaille à côté d'un bras robotisé, sans barrière.*

**Définition.** Un robot conçu pour travailler **en contact direct et sans barrière** avec un humain. Un robot industriel classique, rapide et puissant, est enfermé dans une cage : le cobot, plus lent et plus faible, peut en sortir.

**Comment il reste sûr :** des **capteurs de force et de proximité** détectent un contact ou une approche et le robot s'arrête ou ralentit. C'est une **boucle fermée de sécurité** (chapitre 1) :

```mermaid
flowchart LR
    S["Capteurs de force et de proximité"] --> C["Contrôleur : contact ou humain proche ?"] --> A["Actionneurs : ralentir ou s'arrêter"]
    A --> R(("Robot dans son environnement")) --> S
```

Les normes de sécurité (famille ISO 10218 et ISO/TS 15066, à vérifier pour la version en vigueur) décrivent quatre façons de collaborer : arrêt de sécurité contrôlé, guidage manuel par l'opérateur, **surveillance de la vitesse et de la distance**, et **limitation de la puissance et de la force**.

**Exemple :** un bras qui aide à ranger des colis à côté d'un opérateur, et s'arrête si celui-ci le touche.

### 3. L'essaim de robots (swarm robotics)

*Image : de nombreux petits robots d'entrepôt qui transportent des caisses.*

**Définition.** Un grand nombre de **robots simples** qui se coordonnent **sans chef** : chacun suit les mêmes règles locales et ne communique qu'avec ses **voisins proches**. Le comportement d'ensemble (se rassembler, se disperser, former une chaîne) **émerge** de ces règles.

**Précision sur l'image.** Les flottes de robots d'entrepôt sont **en général coordonnées par un serveur central** : ce n'est donc pas un essaim au sens strict. Un vrai essaim n'a pas de contrôleur central. Un exemple connu : les Kilobots, des petits robots de recherche dont un groupe de plus de mille a été réuni en 2014.

**Démonstration (`simulations/essaim_consensus.py`).** 12 robots placés au hasard. Règle unique : se rapprocher de 20 % du centre des voisins à moins de 6 unités. Résultat mesuré (dispersion = plus grande distance au centre du groupe) :

| Étape | Robots | Dispersion |
|---|---|---|
| 0 | 12 | 6,03 |
| 10 | 12 | 0,88 |
| 20 | 11 (un robot supprimé) | 0,08 |
| 30 et au-delà | 11 | 0,01 puis 0,00 |

Les robots se rassemblent sans chef, et **la perte d'un robot n'arrête pas le groupe** : c'est la **robustesse** de l'approche. (Si la portée est trop petite, le groupe peut se couper en plusieurs paquets : le résultat dépend de la communication.)

| Avantage | Limite |
|---|---|
| robuste à la panne d'un robot | comportement d'ensemble difficile à prévoir et à vérifier |
| extensible : on ajoute des robots | demande une communication fiable entre voisins |
| robots peu coûteux | |

### 4. La robotique souple (soft robotics)

*Image : une structure blanche souple, en forme de tentacule.*

**Définition.** Robots faits de **matériaux déformables** (silicone, textiles, composites) au lieu de pièces rigides articulées. Ils sont souvent actionnés par de l'**air sous pression** : des chambres creuses se gonflent et font **plier** la structure.

**Lien avec le chapitre 1 :** c'est un actionneur **pneumatique**, commandé par un pré-actionneur (une électrovanne) lui-même piloté par le microcontrôleur.

| Avantage | Limite |
|---|---|
| saisit des objets fragiles (fruits, œufs) sans les écraser | difficile à modéliser et à commander précisément |
| s'adapte à une forme irrégulière | moins de force et de précision qu'un bras rigide |
| plus sûr au contact des humains | |

**Exemple :** une pince en silicone pour trier des fruits.

### 5. L'Internet des objets (IoT) et la robotique connectée

*Image : une ville avec des robots, des véhicules et un réseau de connexions.*

**Définition.** Des objets et des robots dotés d'une **liaison sans fil** (Wi-Fi, Bluetooth, LoRa…) qui échangent des données entre eux ou avec des services distants. On parle de **systèmes cyber-physiques** : l'informatique (réseau, données) et le monde physique (capteurs, moteurs) ne forment qu'un seul système.

| Liaison | Portée | Débit | Consommation | Usage |
|---|---|---|---|---|
| Wi-Fi | dizaines de mètres | élevé | élevée | vidéo, serveur web (chapitre 6) |
| Bluetooth (BLE) | quelques mètres | faible | basse | téléphone, accessoires |
| LoRa | plusieurs kilomètres en terrain dégagé | très faible | très basse | capteurs isolés (agriculture, mesures) |

**Un protocole courant : MQTT.** Il fonctionne par **publication / abonnement** (même idée que les topics ROS du chapitre 4) : un capteur *publie* une valeur sur un sujet, par exemple `robot1/distance`, via un serveur intermédiaire (le *broker*) ; tout programme *abonné* à ce sujet la reçoit.

```mermaid
flowchart LR
    CAP["Robot ou capteur"] -- "publie robot1/distance" --> BR["Broker MQTT"]
    BR -- "reçoit" --> TB["Tableau de bord"]
    BR -- "reçoit" --> AL["Programme d'alerte"]
```

**Lien avec les chapitres 5 et 6 :** un Arduino Uno n'a pas de Wi-Fi (il faut un module, ou une carte ESP32 qui l'intègre). Le Raspberry Pi a le Wi-Fi intégré : c'est lui qui servait de serveur dans le mini-projet du chapitre 6.

**Contrepartie :** tout objet connecté est une **porte d'entrée** : sans mot de passe ni chiffrement, n'importe qui peut le piloter (voir la sécurité du mini-projet du chapitre 6).

### 6. Le jumeau numérique (digital twin) et la simulation

*Image : un homme face à une figure humaine virtuelle en fils lumineux.*

**Définition.** Une **réplique virtuelle** d'un système physique, **mise à jour en temps réel** à partir de ses capteurs. À distinguer de la simple **simulation** : on simule un système **avant** de le construire, le jumeau suit un système **réel qui fonctionne**. Outils de simulation de robots : Gazebo, Webots (souvent couplés à ROS).

**Usages :** anticiper une panne, optimiser un réglage, former un opérateur, tester sans risque.

```mermaid
flowchart LR
    SYS["Système réel"] -- "mesures" --> JN["Jumeau numérique"]
    JN -- "prédiction" --> CMP["Comparaison"]
    SYS -- "mesures" --> CMP
    CMP -- "écart trop grand : alerte" --> OP["Opérateur"]
```

**Démonstration (`simulations/jumeau_numerique.py`).** Un moteur s'échauffe vers 60 °C ; à t = 120 s son ventilateur se bloque et il tendrait vers 80 °C. Le jumeau calcule en parallèle la température **d'un moteur sain**. Alerte si l'écart dépasse 5 °C pendant 3 s :

| t | Mesure | Jumeau |
|---|---|---|
| 60 s | 55,5 °C | 55,6 °C |
| 120 s (panne) | 59,7 °C | 59,4 °C |
| **130 s : ALERTE** | 66,1 °C | 59,6 °C |
| 240 s | 79,5 °C | 60,0 °C |

La panne est signalée **10 s** après son début, bien avant d'arriver à 80 °C. C'est la même logique que la boucle fermée du chapitre 1 : on **compare** une mesure à une valeur attendue.

### Récapitulatif : sur quelles briques s'appuie chaque tendance

| Tendance | Capteurs | Actionneurs | Boucle de contrôle | Programmation |
|---|---|---|---|---|
| IA embarquée | micro, caméra, accéléromètre | selon l'application | la décision vient d'un modèle appris | C/C++ (microcontrôleur), Python (Raspberry Pi) |
| Cobots | force, proximité | moteurs du bras | boucle de sécurité | contrôleur industriel |
| Essaim | distance, voisinage | moteurs de roues | règle locale répétée | un même programme sur chaque robot |
| Robotique souple | pression, flexion | pneumatiques | commande en pression | microcontrôleur + électrovannes |
| IoT | tout capteur | tout actionneur | à distance, via un réseau | MQTT, HTTP, Wi-Fi |
| Jumeau numérique | mesures du système réel | aucun, ou pilote le réel | comparaison mesure / modèle | simulation + acquisition de données |

---

## Diapo 14 : Enjeux éthiques et sociétaux

**Problème :** les quatre enjeux sont énoncés mais sans exemple ni piste de réponse.

**À ajouter :**

| Enjeu | Exemple | Piste de réponse | Question à débattre |
|---|---|---|---|
| **Emploi et métiers** | automatisation d'une chaîne de montage ou d'un entrepôt | les **tâches** répétitives disparaissent plus vite que les métiers entiers ; formation continue, nouveaux métiers (maintenance, programmation, supervision) | qui forme les personnes dont le poste change ? |
| **Sécurité et fiabilité** | véhicule autonome, cobot, robot médical | normes, tests, arrêt d'urgence, sécurités redondantes (comme l'arrêt automatique du robot du chapitre 6) | quel niveau de risque est acceptable ? |
| **Protection des données** | caméras et micros d'un robot qui filment son environnement | collecter le **minimum**, traiter localement (IA embarquée), chiffrer, informer les personnes ; en Europe le RGPD, à Madagascar la loi sur la protection des données à caractère personnel (à vérifier la référence exacte) | un robot dans une maison doit-il envoyer des images à l'extérieur ? |
| **Responsabilité juridique** | un robot autonome blesse quelqu'un à la suite d'une décision erronée | responsabilité partagée entre fabricant, développeur du logiciel, exploitant et utilisateur, selon la situation (à vérifier selon le droit applicable) | qui répond quand le programme a « décidé » seul ? |

**Lien avec le cours :** chaque enjeu se traduit par un choix d'ingénieur : prévoir un arrêt d'urgence, journaliser les décisions du programme, limiter les données collectées, documenter les limites du système.

---

## Auto-test (avec réponses)

1. Quelle différence entre TinyML et IA dans le cloud ? Le modèle s'exécute **sur** le microcontrôleur, sans Internet, et les données restent sur l'appareil.
2. Pourquoi une flotte de robots d'entrepôt n'est-elle pas forcément un essaim ? Elle est souvent coordonnée par un **serveur central** ; l'essaim n'a pas de chef.
3. Dans la simulation d'essaim, que se passe-t-il quand un robot disparaît ? Le groupe continue à se rassembler : l'approche est **robuste**.
4. Quelle différence entre simulation et jumeau numérique ? La simulation précède la construction ; le jumeau suit un système **réel** en continu.
5. Dans la démonstration du jumeau, comment la panne est-elle détectée ? En comparant la mesure à la température d'un moteur sain : écart de plus de 5 °C pendant 3 s.
6. Citez deux risques d'un robot connecté à Internet. Prise de contrôle par un tiers (pas d'authentification), fuite des données collectées par ses capteurs.
