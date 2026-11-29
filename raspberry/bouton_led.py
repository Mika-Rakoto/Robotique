"""Exemple 2 (chap. 6) : un bouton poussoir commande une LED.

Câblage (numérotation BCM) :
    LED    : GPIO17 (broche 11) -> 330 ohms -> anode ; cathode -> GND
    Bouton : une patte sur GPIO2 (broche 3), l'autre sur GND (broche 6)
Pas de résistance externe pour le bouton : gpiozero active la résistance de
rappel (pull-up) du Raspberry Pi. Le bouton relâché lit donc « haut » et le
bouton appuyé relie la broche à GND. Les broches GPIO2 et GPIO3 ont de plus une
résistance de rappel fixe sur la carte.

Lancer : python3 bouton_led.py   (arrêt : Ctrl+C)
"""
from gpiozero import Button, LED
from signal import pause

bouton = Button(2)       # pull_up=True par défaut
led = LED(17)

# Version « événements » : le programme ne tourne pas en boucle et n'occupe pas
# un cœur du processeur en permanence.
bouton.when_pressed = led.on
bouton.when_released = led.off

pause()                  # attend indéfiniment les événements

# Version de la diapo (« scrutation », lecture permanente du bouton) :
#
#   from time import sleep
#   while True:
#       if bouton.is_pressed:
#           led.on()
#       else:
#           led.off()
#       sleep(0.01)      # sans cette pause, la boucle occupe un cœur à 100 %
