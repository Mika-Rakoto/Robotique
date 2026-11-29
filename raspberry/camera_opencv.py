"""Exemple 3 (chap. 6) : lecture d'une caméra avec OpenCV et passage en niveaux de gris.

Prérequis : OpenCV pour Python (par exemple `sudo apt install python3-opencv`)
et une caméra USB reconnue comme /dev/video0.
Avec un module caméra ruban (CSI) sous Raspberry Pi OS récent, la caméra ne passe
en général pas par cv2.VideoCapture : utiliser la bibliothèque Picamera2
(à vérifier selon la version du système).

Une fenêtre s'affiche : il faut donc un écran (ou un bureau à distance).
Appuyer sur « q » dans la fenêtre pour quitter.
"""
import cv2

camera = cv2.VideoCapture(0)                 # 0 = première caméra
if not camera.isOpened():
    raise SystemExit("Caméra introuvable : vérifier le branchement")

while True:
    ret, image = camera.read()               # ret = True si l'image a bien été lue
    if not ret:
        break
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)   # une valeur 0-255 par pixel au lieu de 3
    cv2.imshow('Flux camera', gris)
    if cv2.waitKey(1) == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
