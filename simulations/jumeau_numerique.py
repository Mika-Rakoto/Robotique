"""Chap. 7 : jumeau numérique, un exemple minimal de surveillance d'un moteur.

Le « système physique » est simulé : la température d'un moteur monte vers 60 °C.
À t = 120 s, son ventilateur se bloque (panne) : elle monterait alors vers 80 °C.
Le « jumeau » est un modèle du moteur SAIN, calculé en parallèle avec la même
commande. On compare à chaque seconde la mesure et la prédiction du jumeau :
un écart trop grand et durable déclenche une alerte, avant la surchauffe critique.
C'est une boucle de comparaison, comme la boucle fermée du chapitre 1.

Lancer : python3 jumeau_numerique.py
"""
import random

random.seed(2)                       # résultat reproductible
T_AMBIANTE = 25.0                    # °C
TAU = 30.0                           # s : constante de temps de l'échauffement
T_FINALE_SAINE = 60.0                # °C atteints en régime normal
T_FINALE_PANNE = 80.0                # °C atteints ventilateur bloqué
T_PANNE = 120                        # s : instant de la panne
SEUIL = 5.0                          # °C d'écart toléré
DUREE_ALERTE = 3                     # nombre de secondes consécutives au-dessus du seuil

reel = jumeau = T_AMBIANTE
compteur = 0
alerte = None

for t in range(0, 301):              # 1 pas = 1 seconde
    # Système « physique » : température mesurée avec un petit bruit
    cible = T_FINALE_PANNE if t >= T_PANNE else T_FINALE_SAINE
    reel += (cible - reel) / TAU
    mesure = reel + random.gauss(0, 0.3)

    # Jumeau : modèle sain, même équation sans la panne
    jumeau += (T_FINALE_SAINE - jumeau) / TAU

    # Comparaison
    if abs(mesure - jumeau) > SEUIL:
        compteur += 1
    else:
        compteur = 0
    if compteur >= DUREE_ALERTE and alerte is None:
        alerte = t
        print(f"ALERTE à t = {t} s : mesure {mesure:.1f} °C, jumeau {jumeau:.1f} °C")

    if t % 60 == 0:
        print(f"t = {t:3d} s   mesure {mesure:5.1f} °C   jumeau {jumeau:5.1f} °C")
