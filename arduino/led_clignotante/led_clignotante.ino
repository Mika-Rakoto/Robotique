// Exemple 1 (chap. 5) : clignotement d'une LED
// Câblage : D13 -> résistance 330 ohms -> anode (patte longue) de la LED
//           cathode (patte courte, côté plat) -> GND
// La broche 13 commande aussi la LED « L » intégrée à la carte :
// le programme fonctionne donc même sans LED externe.

const int LED = 13;                    // broche de la LED
const unsigned long DEMI_PERIODE = 500; // ms : 500 allumée + 500 éteinte = 1 Hz

void setup() {
  pinMode(LED, OUTPUT);                // la broche 13 est une sortie
}

void loop() {
  digitalWrite(LED, HIGH);             // 5 V sur la broche : la LED s'allume
  delay(DEMI_PERIODE);
  digitalWrite(LED, LOW);              // 0 V sur la broche : la LED s'éteint
  delay(DEMI_PERIODE);
}
