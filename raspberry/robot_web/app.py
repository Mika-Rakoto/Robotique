"""Mini-projet (chap. 6) : robot piloté à distance via un serveur web (Flask).

Architecture : le Raspberry Pi (haut niveau) héberge la page web et la caméra.
Les boutons de la page envoient des ordres d'un caractère à l'Arduino (bas niveau)
par la liaison série USB. L'Arduino exécute `arduino/esclave_serie/esclave_serie.ino`.

    navigateur --HTTP--> Flask (Raspberry Pi) --série USB--> Arduino --> L298N --> moteurs

Ordres : A = avancer, R = reculer, G = tourner à gauche, D = tourner à droite, S = arrêter.

Prérequis : pip/apt `flask`, `pyserial`, `opencv-python` (ou python3-opencv).
Lancer :   python3 app.py   puis ouvrir http://<adresse-du-Raspberry-Pi>:5000

Attention : cette page n'a AUCUNE authentification. N'importe quel appareil du même
réseau peut piloter le robot. À réserver à un réseau de confiance (pas de Wi-Fi public).
"""
import threading
import time

import cv2
from flask import Flask, Response, render_template_string

try:
    import serial                      # pyserial
except ImportError:                    # permet de tester la page sans pyserial
    serial = None

PORT_SERIE = "/dev/ttyACM0"            # une carte Uno apparaît le plus souvent ainsi (sinon /dev/ttyUSB0)
VITESSE_SERIE = 9600                   # identique à Serial.begin() dans le sketch Arduino
INDEX_CAMERA = 0
LARGEUR, HAUTEUR = 640, 480            # petite résolution : flux plus fluide sur un Raspberry Pi

ORDRES = {"avancer": "A", "reculer": "R", "gauche": "G", "droite": "D", "stop": "S"}

app = Flask(__name__)
verrou_serie = threading.Lock()        # Flask traite plusieurs requêtes en parallèle
arduino = None
camera = None


def ouvrir_serie():
    """Ouvre la liaison série. Sans Arduino, le serveur démarre quand même (mode simulation)."""
    global arduino
    if serial is None:
        print("[simulation] pyserial absent : les ordres sont seulement affichés")
        return
    try:
        arduino = serial.Serial(PORT_SERIE, VITESSE_SERIE, timeout=1)
        # L'ouverture du port redémarre la carte Uno : on attend la fin du démarrage.
        time.sleep(2)
        print("Arduino connecté sur", PORT_SERIE)
    except (OSError, serial.SerialException) as erreur:
        print("[simulation] Arduino introuvable (", erreur, ") : les ordres sont seulement affichés")


def envoyer(ordre):
    with verrou_serie:
        if arduino is not None:
            arduino.write(ordre.encode("ascii"))
        else:
            print("ordre :", ordre)


def flux_video():
    """Générateur MJPEG : une suite d'images JPEG que le navigateur affiche comme une vidéo."""
    global camera
    if camera is None:
        camera = cv2.VideoCapture(INDEX_CAMERA)
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, LARGEUR)
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, HAUTEUR)
    while True:
        ok, image = camera.read()
        if not ok:
            break
        ok, jpeg = cv2.imencode(".jpg", image)
        if not ok:
            continue
        yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + jpeg.tobytes() + b"\r\n")


PAGE = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Robot</title>
<style>
  body { font-family: sans-serif; text-align: center; margin: 0.5em; }
  img  { max-width: 100%; border: 1px solid #888; }
  button { width: 6em; height: 3.5em; margin: 0.2em; font-size: 1.1em; touch-action: none; }
</style></head><body>
<h1>Robot</h1>
<img src="/video" alt="Flux de la caméra">
<div><button data-o="avancer">Avancer</button></div>
<div>
  <button data-o="gauche">Gauche</button>
  <button data-o="stop">Stop</button>
  <button data-o="droite">Droite</button>
</div>
<div><button data-o="reculer">Reculer</button></div>
<script>
  // Tant qu'on maintient le bouton, l'ordre est renvoyé toutes les 200 ms ;
  // au relâchement on envoie « stop ». Le sketch Arduino s'arrête seul si les ordres cessent.
  let minuterie = null;
  const envoyer = o => fetch('/cmd/' + o, {method: 'POST'});
  function demarrer(o) {
    if (o === 'stop') { envoyer('stop'); return; }
    envoyer(o);
    minuterie = setInterval(() => envoyer(o), 200);
  }
  function relacher() {
    if (minuterie === null) return;
    clearInterval(minuterie); minuterie = null;
    envoyer('stop');
  }
  document.querySelectorAll('button').forEach(b => {
    b.addEventListener('pointerdown', () => demarrer(b.dataset.o));
    ['pointerup', 'pointerleave', 'pointercancel'].forEach(e => b.addEventListener(e, relacher));
  });
</script></body></html>"""


@app.route("/")
def accueil():
    return render_template_string(PAGE)


@app.route("/video")
def video():
    return Response(flux_video(), mimetype="multipart/x-mixed-replace; boundary=frame")


@app.route("/cmd/<action>", methods=["POST"])
def commande(action):
    if action not in ORDRES:
        return ("ordre inconnu", 400)
    envoyer(ORDRES[action])
    return ("", 204)


if __name__ == "__main__":
    ouvrir_serie()
    # host="0.0.0.0" : accessible depuis un téléphone ou un PC du même réseau
    app.run(host="0.0.0.0", port=5000, threaded=True)
