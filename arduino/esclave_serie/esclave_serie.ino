// Arduino « esclave » (chap. 6, mini-projet du robot piloté via serveur web)
// Le Raspberry Pi envoie un caractère par la liaison série USB :
//   'A' avancer, 'R' reculer, 'G' tourner à gauche, 'D' tourner à droite, 'S' arrêter.
// L'Arduino garde le temps réel : il s'arrête de lui-même si
//   - aucun ordre n'arrive pendant 500 ms (réseau coupé, page fermée),
//   - un obstacle est détecté à moins de 15 cm en marche avant.
//
// Brochage identique au mini-projet du chap. 5 :
//   L298N  : ENA=5, IN1=2, IN2=4, ENB=6, IN3=7, IN4=8
//   HC-SR04: TRIG=9, ECHO=10

const int ENA = 5, IN1 = 2, IN2 = 4;
const int ENB = 6, IN3 = 7, IN4 = 8;
const int TRIG = 9, ECHO = 10;

const int  VITESSE = 180;                    // 0 à 255
const long SEUIL_CM = 15;
const unsigned long DELAI_SANS_ORDRE_MS = 500;
const unsigned long PERIODE_MESURE_MS = 60;

unsigned long dernierOrdre = 0;
unsigned long derniereMesure = 0;
bool enAvant = false;                        // vrai pendant une marche avant

void arreter();                              // déclaration avancée

void initMoteurs() {
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  arreter();
}

void moteurGauche(int sens) {                // 1 avant, -1 arrière, 0 arrêt
  digitalWrite(IN1, sens > 0);
  digitalWrite(IN2, sens < 0);
  analogWrite(ENA, sens == 0 ? 0 : VITESSE);
}

void moteurDroit(int sens) {
  digitalWrite(IN3, sens > 0);
  digitalWrite(IN4, sens < 0);
  analogWrite(ENB, sens == 0 ? 0 : VITESSE);
}

void avancer()       { moteurGauche( 1); moteurDroit( 1); enAvant = true; }
void reculer()       { moteurGauche(-1); moteurDroit(-1); enAvant = false; }
void tournerGauche() { moteurGauche(-1); moteurDroit( 1); enAvant = false; }
void tournerDroite() { moteurGauche( 1); moteurDroit(-1); enAvant = false; }
void arreter()       { moteurGauche( 0); moteurDroit( 0); enAvant = false; }

long lireDistanceCm() {                      // 999 si aucun écho
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long duree = pulseIn(ECHO, HIGH, 30000UL);
  if (duree == 0) return 999;
  return (long)(duree * 0.0343 / 2);
}

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  initMoteurs();
  Serial.begin(9600);                        // même vitesse que le programme Python
}

void loop() {
  unsigned long maintenant = millis();

  // 1. Lecture des ordres reçus
  while (Serial.available() > 0) {
    char c = Serial.read();
    dernierOrdre = maintenant;
    switch (c) {
      case 'A': avancer();       break;
      case 'R': reculer();       break;
      case 'G': tournerGauche(); break;
      case 'D': tournerDroite(); break;
      case 'S': arreter();       break;
      default:  break;                       // caractère inconnu : ignoré
    }
  }

  // 2. Sécurité : plus d'ordre depuis 500 ms
  if (maintenant - dernierOrdre > DELAI_SANS_ORDRE_MS) {
    arreter();
  }

  // 3. Sécurité : obstacle devant pendant une marche avant
  if (enAvant && maintenant - derniereMesure >= PERIODE_MESURE_MS) {
    derniereMesure = maintenant;
    if (lireDistanceCm() < SEUIL_CM) {
      arreter();
    }
  }
}
