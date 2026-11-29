"""Exemple 1 (chap. 6) : clignotement d'une LED avec gpiozero.

Câblage (numérotation BCM) :
    GPIO17 (broche physique 11) -> résistance 330 ohms -> anode (patte longue) de la LED
    cathode (patte courte)      -> GND (broche physique 9, voisine de la 11)

Le Raspberry Pi travaille en 3,3 V : utiliser une LED rouge, jaune ou verte.
Une LED bleue ou blanche (environ 3,2 V de tension de seuil) éclairerait à peine.

Lancer : python3 led_clignotante.py   (arrêt : Ctrl+C)
"""
from gpiozero import LED
from time import sleep

led = LED(17)            # numérotation BCM : GPIO17 (équivalent à LED("BOARD11"))

try:
    while True:
        led.on()         # 3,3 V sur la broche : la LED s'allume
        sleep(0.5)
        led.off()        # 0 V : la LED s'éteint
        sleep(0.5)
except KeyboardInterrupt:
    pass                 # Ctrl+C : on sort proprement de la boucle
finally:
    led.close()          # libère la broche

# Variante équivalente, sans boucle : gpiozero fait clignoter la LED en tâche de fond.
#   led.blink(on_time=0.5, off_time=0.5)
#   from signal import pause; pause()
