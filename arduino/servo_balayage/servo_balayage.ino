// Exemple 3 (chap. 5) : commande d'un servo-moteur (type SG90)
// Câblage : fil marron ou noir -> GND, fil rouge -> 5V, fil orange ou jaune (signal) -> D9
// Partie 1 : trois positions fixes (0°, 90°, 180°), comme sur la diapo.
// Partie 2 : balayage progressif de 0° à 180° puis retour.

#include <Servo.h>

Servo monServo;
const int BROCHE_SERVO = 9;   // n'importe quelle broche numérique convient (voir compléments)

void setup() {
  monServo.attach(BROCHE_SERVO);
}

void loop() {
  // Partie 1 : positions fixes
  monServo.write(0);          // position 0°
  delay(1000);                // laisse le temps au servo d'atteindre la position
  monServo.write(90);         // position 90°
  delay(1000);
  monServo.write(180);        // position 180°
  delay(1000);

  // Partie 2 : balayage, 1° tous les 15 ms
  for (int angle = 0; angle <= 180; angle++) {
    monServo.write(angle);
    delay(15);
  }
  for (int angle = 180; angle >= 0; angle--) {
    monServo.write(angle);
    delay(15);
  }
}
