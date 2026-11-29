// Exemple 2 (chap. 5) : mesure de distance avec le capteur à ultrasons HC-SR04
// Câblage : VCC -> 5V, GND -> GND, TRIG -> D9, ECHO -> D10
// Ouvrir le moniteur série à 9600 bauds pour lire les mesures.

const int trigPin = 9;
const int echoPin = 10;

// Délai maximal d'attente de l'écho : 30 ms correspondent à environ 5 m aller-retour.
// Sans ce délai, pulseIn() attend 1 s quand il n'y a aucun écho.
const unsigned long DELAI_MAX_US = 30000;

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  Serial.begin(9600);
}

void loop() {
  // 1. Impulsion de déclenchement : 2 µs à LOW (état propre), puis 10 µs à HIGH
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // 2. Durée (en µs) pendant laquelle ECHO reste à HIGH = temps aller-retour du son
  unsigned long duree = pulseIn(echoPin, HIGH, DELAI_MAX_US);

  // 3. Conversion : vitesse du son = 0,0343 cm/µs, et le son fait l'aller-retour
  if (duree == 0) {
    Serial.println("Pas d'echo (hors portee)");   // pulseIn renvoie 0 en cas de délai dépassé
  } else {
    float distance_cm = duree * 0.0343 / 2;
    Serial.print("Distance : ");
    Serial.print(distance_cm);
    Serial.println(" cm");
  }
  delay(200);                          // au moins 60 ms entre deux mesures
}
