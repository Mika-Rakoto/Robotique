# Passage de relais : compléments du cours « Introduction à l'automatisme et à la robotique »

> **À lire en premier par tout Claude qui reprend ce travail.**
> L'étudiant est sur le forfait gratuit : plusieurs Claude se relaient. Tout l'état du travail vit dans ce dépôt, pas dans les conversations.

## 1. Contexte et demande

- Cours : TC-IOT, L1 Ingénierie Informatique. 7 chapitres de diapos (PDF) + un support de cours + les notes manuscrites mises au propre.
- Langue de travail : **français**.
- Demande de l'étudiant : dans les PDF, certaines parties **manquent** (diapos « Fonctionnement : » vides, images sans légende, code sans explication, chapitres sans exercice résolu). D'autres zones sont **floues ou illisibles** (schémas flous, texte minuscule, schéma tronqué). Il faut **rédiger le contenu manquant**, de façon **logique, précise et déterminée** (pas de généralités vagues), puis le ranger ici pour que le Claude suivant continue.
- Cible : un étudiant de L1 qui programme déjà en C et en Python. Le niveau doit rester L1, avec des définitions nettes, des exemples chiffrés et du code qui fonctionne.

## 2. Fichiers sources (NON versionnés)

Les 8 PDF d'origine sont dans une archive `cours.zip` jointe par l'étudiant dans sa conversation :

`Automatisme - Chap. 1.pdf` (18 p.), `Chap. 2` (18 p.), `Chap. 3` (12 p.), `Chap. 4` (14 p.), `Chap. 5` (14 p.), `Chap. 6 et 7` (14 p.), `Automatisme_Robotique_Noteshelf.pdf` (17 p., notes manuscrites, chap. 1 à 3 pour l'instant) et `Cours TC-IOT.pdf` (support de cours, 19 p. : s'arrête au chapitre 7, les TD/devoirs/examen annoncés n'y sont pas).

- **Ne pas committer ces PDF** : le dépôt est public et ce sont les supports de l'enseignant.
- Si les PDF ne sont pas accessibles dans votre conversation, demandez à l'étudiant de ré-attacher le zip. Ce fichier contient un inventaire diapo par diapo qui suffit pour travailler.
- Les diapos sont en grande partie des images : `pdftotext` ne voit presque rien. Pour voir une diapo : `pdftoppm -jpeg -r 110 -f N -l N fichier.pdf sortie`, puis la lire. Pour un survol : planches-contact de 9 diapos à 520 px de large (peu coûteux en jetons).

## 3. Conventions des fichiers de compléments

Un fichier par chapitre dans `complements/`. Pour chaque diapo concernée :

```
## Diapo N : Titre de la diapo
**Problème :** manquant | flou | incorrect | doublon
**À ajouter / à corriger :** contenu prêt à coller sur la diapo (français, phrases courtes)
```

Règles :
- Numéro de diapo = numéro de page du PDF du chapitre.
- Distinguer **Complément** (ajout pédagogique) et **Correction** (erreur ou incohérence dans la source).
- Schémas : Mermaid (rendu natif sur GitHub) ou tableaux. Pas d'images binaires lourdes.
- Code : Arduino dans `arduino/<nom>/<nom>.ino` (le dossier porte le même nom que le `.ino`), Python Raspberry Pi dans `raspberry/`. Il doit être cohérent avec les exemples du cours (mêmes broches, même style).
- Chiffres vérifiables (formules, valeurs de composants). Si un point n'est pas certain, écrire `(à vérifier)` plutôt qu'inventer.
- Ne pas recopier longuement le texte de l'enseignant : reformuler et compléter.
- Commits en français, petits et fréquents. Suivre l'attribution (`Co-Authored-By`, lien de session) demandée par votre propre session.

## 4. État d'avancement

| Chap. | Fichier | Statut |
|---|---|---|
| 1 | `complements/chap1-definitions-automatisme.md` | ✅ fait |
| 2 | `complements/chap2-architecture-systemes.md` | ✅ fait (inclut un feu piéton en C) |
| 3 | `complements/chap3-robotique.md` | ✅ fait (formules vérifiées par calcul) |
| 4 | `complements/chap4-programmation.md` | ✅ fait |
| 5 | `complements/chap5-arduino.md` + `arduino/` | ✅ fait (4 sketches, syntaxe vérifiée par compilation sur une maquette de l'API Arduino) |
| 6 | `complements/chap6-raspberry-pi.md` + `raspberry/` | ✅ fait (inclut l'exemple caméra et le mini-projet Flask, absents des diapos) |
| 7 | `complements/chap7-nouvelles-approches.md` + `simulations/` | ✅ fait |

## 5. Inventaire des trous, diapo par diapo

### Chap. 1 (18 diapos)
- [x] 10 : schéma de la structure d'un système automatisé flou
- [x] 11 : boucle ouverte, « Fonctionnement : » vide + schéma flou
- [x] 12 : boucle fermée, « Fonctionnement : » vide + schéma flou et tronqué (« propreté désirée » coupé)
- [x] 14 : tableau de 37 modules sans légende ni explication (mélange capteurs et actionneurs)
- [x] 15 : pré-actionneurs : images sans texte
- [x] 16 : actionneurs : image sans texte (légendes en partie en arabe)
- [x] 18 : PID, feedback, top-down, bottom-up et API cités mais jamais définis
- Correction : le servomoteur est un **actionneur** (le cahier le range à tort sous pré-actionneurs)

### Chap. 2 (18 diapos)
- [x] 3-4 : logique séquentielle sans exemple ni bascules ; « circuits usuels » (additionneur, multiplexeur…) cités sans contenu
- [x] absente : méthode des tableaux de Karnaugh (citée en 4 et 8)
- [x] 6 : lois de De Morgan absentes
- [x] 11 : règles du GRAFCET en texte minuscule ; règle 5 absente
- [x] 12 : feu piéton : étapes numérotées 1-2-3 mais « retour à l'étape 0 » (correction)
- [x] 14-15 : schémas d'un API sans explication
- [x] 16 : langages de programmation des API absents
- Doublons : 2 et 18 (sommaires)

### Chap. 3 (12 diapos)
- [x] 2-3 : doublons du chap. 2 (API)
- [x] 7 : 9 photos de robots sans explication (fautes de légende : « Rumba », « Riba »)
- [x] 9 : degrés de liberté, image annotée illisible, pas d'exemple chiffré
- [x] 10 : tableau des capteurs sans principe de fonctionnement
- [x] 11 : cinématique sans figure ni formule

### Chap. 4 (14 diapos)
- [x] 2 : doublon (« À retenir » du chap. 3)
- [x] 10 : pseudocode sans explication
- [x] 11 : machine à états finis, schéma flou, pas de table de transitions
- [x] 12 : ROS sans exemple concret
- [x] 13 : suivi de ligne sans table de vérité ni code

### Chap. 5 (14 diapos)
- [x] 3-5 : architecture du microcontrôleur, diagramme de l'ATmega328 (illisible), carte Uno : schémas sans légende
- [x] 7 : famille Arduino sans explication (légendes douteuses)
- [x] 8 : IDE et structure d'un programme sans explication
- [x] 9-10 : LED sans calcul de résistance ni explication du câblage
- [x] 11-12 : HC-SR04 sans câblage ni explication du calcul de distance
- [x] 13 : servomoteur sans câblage (commentaire « broche PWM » imprécis)
- [x] 14 : mini-projet : cahier des charges seul ; manque câblage L298N, algorithme, code complet

### Chap. 6 et 7 (14 diapos)
- [x] 2 : doublon du chap. 5 (mini-projet)
- [x] 4-5 : caractéristiques du Raspberry Pi illisibles (fond sombre, texte anglais)
- [x] 6 : carte annotée en anglais
- [x] 8 : famille Raspberry Pi sans explication
- [x] 9 : brochage GPIO illisible (il faut un tableau des 40 broches)
- [x] 10-11 : LED et bouton sans schéma de câblage
- [x] absent des diapos mais présent dans le support : exemple 3 (caméra/OpenCV) et mini-projet « robot piloté via serveur web (Flask) »
- [x] 13 : 6 images sans texte (IA embarquée, cobots, swarm, soft robotics, IoT, digital twin)

### Hors périmètre actuel
- TD 1 à 4, devoirs 1 et 2, examen type : annoncés dans le sommaire du support mais **absents des PDF**. Demander à l'étudiant de les envoyer.
- Le fichier Noteshelf ne couvre que les chap. 1 à 3 (le chap. 4 est « en cours »).

## 6. Prochaines étapes (dans l'ordre)

1. ~~Rédiger les chapitres restants (chap. 6 puis 7).~~ Fait : les 7 chapitres sont rédigés.
2. Relecture croisée : cohérence des broches, des formules et du vocabulaire entre chapitres. *Début fait : les broches ENA/ENB/IN1-4, TRIG/ECHO sont identiques dans les chap. 4, 5, 6 et dans les 5 sketches ; les 11 schémas Mermaid des chap. 5 à 7 se rendent. Reste à relire les chap. 1 à 4 avec un œil neuf, et à demander à l'étudiant de relire les points « à vérifier ».*
3. Demander à l'étudiant quel format final il veut pour les diapos complétées (PDF complet, PPTX, ou compléments à imprimer).
4. Flashcards interactives et quiz progressif à partir des compléments.
5. Traiter les TD/devoirs/examen quand ils sont fournis.

## 7. Journal

- 2026-11-29 (Claude Sonnet 5.5) : lecture des 8 PDF, inventaire visuel de toutes les diapos, création de ce dossier de relais.
- 2026-11-29 (Claude Sonnet 5.5) : chapitres 1 et 2 rédigés et poussés.
- 2026-11-29 (Claude Sonnet 5.5) : chapitres 3 et 4 rédigés. **Brochage de référence du mini-projet (chap. 5) : L298N ENA=5, IN1=2, IN2=4, ENB=6, IN3=7, IN4=8 ; HC-SR04 TRIG=9, ECHO=10 ; capteurs IR de ligne 11 et 12.** Le chap. 4 y renvoie : le chap. 5 doit définir `initMoteurs()`, `avancer()`, `reculer()`, `tournerGauche()`, `tournerDroite()`, `arreter()`.
- 2026-11-29 (Claude Sonnet 5.5) : chapitre 5 rédigé (`complements/chap5-arduino.md`) et 4 sketches dans `arduino/` : `led_clignotante`, `hc_sr04`, `servo_balayage`, `mini_projet_robot`. Le mini-projet définit `initMoteurs()`, `avancer()`, `reculer()`, `tournerGauche()`, `tournerDroite()`, `arreter()` avec le brochage de référence. **Points à connaître pour la suite :** (1) corrections signalées dans le chap. 5 : étiquette « Bus de données » en double (diapo 3), EEPROM rangée avec la mémoire de programme (diapo 3), photo « Arduino Uno » qui est en fait l'Esplora (diapo 7), commentaire « broche PWM » du servo (diapo 13) ; (2) la carte « Arduino V2 » de la diapo 7 n'est pas identifiée avec certitude (marquée à vérifier) ; (3) les sketches n'ont pas été testés sur une vraie carte, seulement compilés en syntaxe sur une maquette. Le Raspberry Pi (chap. 6) travaille en 3,3 V : renvoyer au diviseur de tension de `ECHO` mentionné diapo 11 du chap. 5.
- 2026-11-29 (Claude Sonnet 5.5) : chapitres 6 et 7 rédigés. Chap. 6 : `complements/chap6-raspberry-pi.md`, scripts `raspberry/` (`led_clignotante.py`, `bouton_led.py`, `camera_opencv.py`, `detection_couleur.py`, `robot_web/app.py`) et `arduino/esclave_serie/esclave_serie.ino` (Arduino esclave : ordres A/R/G/D/S par série, arrêt si aucun ordre pendant 500 ms, arrêt si obstacle < 15 cm). Chap. 7 : `complements/chap7-nouvelles-approches.md` et `simulations/` (`essaim_consensus.py`, `jumeau_numerique.py`, exécutés : l'essaim converge, la panne du jumeau est détectée 10 s après son début). **Corrections signalées** : « Raspbian » devenu Raspberry Pi OS (chap. 6, diapo 4) ; broche 28 légendée GPIO07 au lieu de GPIO1 (diapo 9) ; l'image « swarm » montre des robots d'entrepôt, en général coordonnés par un serveur central (chap. 7, diapo 13). **Vérifications faites** : scripts Python compilés, détection de couleur testée sur des images de synthèse, routes Flask testées avec le client de test (mode simulation, sans Arduino), 5 sketches Arduino compilés en syntaxe sur une maquette de l'API. **Non testé sur du vrai matériel** : câblage, caméra, Arduino, `gpiozero` et `pyserial` (non installés dans l'environnement de travail). Points marqués « à vérifier » : modèle de la carte « Arduino V2 » (chap. 5), années et processeurs de la famille Raspberry Pi, références juridiques (chap. 7), normes ISO des cobots, `Picamera2` et `RPi.GPIO` selon la version du système. **Reste à faire** : choisir avec l'étudiant le format final (PDF complet, PPTX ou compléments à imprimer), puis flashcards/quiz, puis TD/devoirs/examen quand ils seront fournis.
