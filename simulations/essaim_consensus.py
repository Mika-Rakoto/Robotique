"""Chap. 7 : robotique en essaim, un exemple minimal de comportement collectif.

Chaque robot connaît seulement la position de ses voisins proches (rayon RAYON).
Règle unique, identique pour tous : « me rapprocher un peu du centre de mes voisins ».
Il n'y a aucun chef et aucun contrôleur central. Pourtant les robots se rassemblent.
À la 20e étape on supprime un robot : le groupe continue (robustesse de l'essaim).

Lancer : python3 essaim_consensus.py
"""
import math
import random

random.seed(1)                 # résultat reproductible
N = 12                         # nombre de robots
RAYON = 6.0                    # portée de communication
GAIN = 0.2                     # part de la distance parcourue à chaque étape
ETAPES = 60

robots = [[random.uniform(0, 10), random.uniform(0, 10)] for _ in range(N)]


def dispersion(groupe):
    """Plus grande distance entre un robot et le centre du groupe (mesure d'ensemble)."""
    cx = sum(r[0] for r in groupe) / len(groupe)
    cy = sum(r[1] for r in groupe) / len(groupe)
    return max(math.hypot(r[0] - cx, r[1] - cy) for r in groupe)


def un_pas(groupe):
    nouveau = []
    for i, (x, y) in enumerate(groupe):
        voisins = [(a, b) for j, (a, b) in enumerate(groupe)
                   if j != i and math.hypot(a - x, b - y) <= RAYON]
        if voisins:
            mx = sum(a for a, _ in voisins) / len(voisins)
            my = sum(b for _, b in voisins) / len(voisins)
            x, y = x + GAIN * (mx - x), y + GAIN * (my - y)
        nouveau.append([x, y])
    return nouveau


print("étape  robots  dispersion")
for etape in range(ETAPES + 1):
    if etape == 20:
        robots.pop(0)          # panne : un robot disparaît
    if etape % 10 == 0:
        print(f"{etape:5d}  {len(robots):6d}  {dispersion(robots):10.2f}")
    robots = un_pas(robots)
