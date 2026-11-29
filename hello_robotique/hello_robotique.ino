// Hello Robotique
// Premier programme Arduino : affiche un message sur le moniteur série
// et fait clignoter la LED intégrée de la carte.

const unsigned long DELAI_MS = 1000;  // durée de chaque état de la LED

void setup() {
  Serial.begin(9600);            // démarre la communication série à 9600 bauds
  pinMode(LED_BUILTIN, OUTPUT);  // la LED intégrée est une sortie
}

void loop() {
  Serial.println("Hello Robotique !");
  digitalWrite(LED_BUILTIN, HIGH);  // allume la LED
  delay(DELAI_MS);
  digitalWrite(LED_BUILTIN, LOW);   // éteint la LED
  delay(DELAI_MS);
}
