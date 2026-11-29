// Mini-projet (chap. 5) : robot évitant les obstacles
// Machine à états : AVANCER -> RECULER -> TOURNER -> AVANCER
//
// Brochage de référence (identique aux compléments du chap. 4) :
//   L298N  : ENA=5 (PWM), IN1=2, IN2=4   -> moteur gauche (sorties OUT1/OUT2)
//            ENB=6 (PWM), IN3=7, IN4=8   -> moteur droit  (sorties OUT3/OUT4)
//   HC-SR04: TRIG=9, ECHO=10
// Les capteurs infrarouges de suivi de ligne (broches 11 et 12) ne servent pas ici.

// ---------- Broches ----------
const int ENA = 5, IN1 = 2, IN2 = 4;
const int ENB = 6, IN3 = 7, IN4 = 8;
const int TRIG = 9, ECHO = 10;

// ---------- Paramètres réglables ----------
const int  VITESSE         = 180;     // 0 (arrêt) à 255 (pleine vitesse)
const long SEUIL_CM        = 15;      // distance de détection d'un obstacle
const unsigned long PERIODE_MESURE_MS = 60;   // le HC-SR04 demande environ 60 ms entre deux mesures
const unsigned long DUREE_RECUL_MS    = 500;
const long TOURNER_MIN_MS  = 300;     // durée minimale de la rotation
const long TOURNER_MAX_MS  = 900;     // durée maximale (à calibrer sur votre châssis)

// ---------- Machine à états ----------
enum Etat { AVANCER, RECULER, TOURNER };
Etat etat = AVANCER;
unsigned long debutEtat = 0;          // instant d'entrée dans l'état courant
unsigned long derniereMesure = 0;
unsigned long dureeRotation = 0;      // durée tirée au hasard pour l'état TOURNER

// ---------- Fonctions moteurs ----------
// Table de vérité d'un pont : IN_A / IN_B = HIGH/LOW avant, LOW/HIGH arrière,
// LOW/LOW ou HIGH/HIGH arrêt. ENx règle la vitesse (PWM).

void arreter();                        // déclaration avancée (utilisée par initMoteurs)

void initMoteurs() {
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  arreter();
}

void moteurGauche(int sens) {          // sens : 1 avant, -1 arrière, 0 arrêt
  digitalWrite(IN1, sens > 0);
  digitalWrite(IN2, sens < 0);
  analogWrite(ENA, sens == 0 ? 0 : VITESSE);
}

void moteurDroit(int sens) {
  digitalWrite(IN3, sens > 0);
  digitalWrite(IN4, sens < 0);
  analogWrite(ENB, sens == 0 ? 0 : VITESSE);
}

void avancer()       { moteurGauche( 1); moteurDroit( 1); }
void reculer()       { moteurGauche(-1); moteurDroit(-1); }
void tournerGauche() { moteurGauche(-1); moteurDroit( 1); }   // pivot sur place
void tournerDroite() { moteurGauche( 1); moteurDroit(-1); }   // pivot sur place
void arreter()       { moteurGauche( 0); moteurDroit( 0); }

// ---------- Capteur ----------
// Renvoie la distance en cm, ou 999 si aucun écho n'est reçu.
// Ne jamais renvoyer 0 : le robot y verrait un obstacle collé à lui.
long lireDistanceCm() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long duree = pulseIn(ECHO, HIGH, 30000UL);   // 30 ms de délai maximal
  if (duree == 0) return 999;
  return (long)(duree * 0.0343 / 2);
}

void changerEtat(Etat nouveau) {
  etat = nouveau;
  debutEtat = millis();
}

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  initMoteurs();
  randomSeed(analogRead(A0));          // A0 non connectée : bruit, donc graine différente à chaque démarrage
  Serial.begin(9600);
  delay(2000);                         // 2 s pour poser le robot au sol avant qu'il parte
}

void loop() {
  unsigned long maintenant = millis();

  switch (etat) {
    case AVANCER:
      avancer();
      if (maintenant - derniereMesure >= PERIODE_MESURE_MS) {
        derniereMesure = maintenant;
        long d = lireDistanceCm();
        Serial.print("Distance : ");
        Serial.println(d);
        if (d < SEUIL_CM) {            // obstacle : on recule
          reculer();
          changerEtat(RECULER);
        }
      }
      break;

    case RECULER:
      if (maintenant - debutEtat >= DUREE_RECUL_MS) {
        dureeRotation = random(TOURNER_MIN_MS, TOURNER_MAX_MS + 1);
        if (random(2) == 0) tournerGauche(); else tournerDroite();   // sens aléatoire aussi
        changerEtat(TOURNER);
      }
      break;

    case TOURNER:
      if (maintenant - debutEtat >= dureeRotation) {
        derniereMesure = maintenant;   // évite une mesure immédiate pendant la reprise
        changerEtat(AVANCER);
      }
      break;
  }
}
