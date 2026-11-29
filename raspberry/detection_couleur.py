"""Prolongement de l'exemple 3 (chap. 6) : détecter une couleur et décider d'une direction.

Principe : convertir l'image en HSV, ne garder que les pixels « verts », calculer le
centre de ces pixels et le comparer aux tiers gauche / centre / droite de l'image.
Les bornes sont à ajuster selon l'éclairage et l'objet.
Dans OpenCV, la teinte H va de 0 à 179 (vert environ 40 à 80), S et V de 0 à 255.

Lancer : python3 detection_couleur.py   (« q » pour quitter)
"""
import cv2
import numpy as np

BAS = np.array([40, 80, 60])        # borne basse (H, S, V)
HAUT = np.array([80, 255, 255])     # borne haute
AIRE_MIN = 500                      # nombre minimal de pixels pour accepter la détection


def analyser(image):
    """Renvoie (decision, cx) : decision parmi 'aucun', 'gauche', 'centre', 'droite'."""
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    masque = cv2.inRange(hsv, BAS, HAUT)            # 255 si le pixel est dans la plage, sinon 0
    m = cv2.moments(masque, binaryImage=True)
    if m["m00"] < AIRE_MIN:                         # m00 = nombre de pixels détectés
        return "aucun", None
    cx = int(m["m10"] / m["m00"])                   # abscisse du centre de gravité
    largeur = image.shape[1]
    if cx < largeur / 3:
        return "gauche", cx
    if cx > 2 * largeur / 3:
        return "droite", cx
    return "centre", cx


if __name__ == "__main__":
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise SystemExit("Caméra introuvable : vérifier le branchement")
    while True:
        ret, image = camera.read()
        if not ret:
            break
        decision, cx = analyser(image)
        print(decision, cx)                         # « gauche » -> le robot devrait tourner à gauche
        cv2.imshow('Flux camera', image)
        if cv2.waitKey(1) == ord('q'):
            break
    camera.release()
    cv2.destroyAllWindows()
