#define IN1 18
#define IN2 19
#define RED 25
#define YELLOW 26
#define GREEN 27

char currentState = 'S';
char requestedState = 'S';

unsigned long lastCommandTime = 0;
unsigned long stoppedAt = 0;

const unsigned long TIMEOUT = 600;
const unsigned long DEAD_TIME = 100;

void stopMotor() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);

  digitalWrite(RED, HIGH);
  digitalWrite(YELLOW, LOW);
  digitalWrite(GREEN, LOW);

  if (currentState != 'S') {
    stoppedAt = millis();
    currentState = 'S';
    Serial.println("STOP");
  }
}

void forwardMotor() {
  digitalWrite(IN2, LOW);
  digitalWrite(IN1, HIGH);

  digitalWrite(RED, LOW);
  digitalWrite(YELLOW, LOW);
  digitalWrite(GREEN, HIGH);

  currentState = 'F';
  Serial.println("FORWARD");
}

void reverseMotor() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);

  digitalWrite(RED, LOW);
  digitalWrite(YELLOW, HIGH);
  digitalWrite(GREEN, LOW);

  currentState = 'R';
  Serial.println("REVERSE");
}

void setup() {
  Serial.begin(115200);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(RED, OUTPUT);
  pinMode(YELLOW, OUTPUT);
  pinMode(GREEN, OUTPUT);

  stopMotor();
  stoppedAt = millis();

  Serial.println("System Ready");
  Serial.println("F - Forward");
  Serial.println("R - Reverse");
  Serial.println("S - Stop");
}

void loop() {
  while (Serial.available() > 0) {
    char command = Serial.read();

    if (command == 'F' ||
        command == 'R' ||
        command == 'S') {

      requestedState = command;
      lastCommandTime = millis();

      if (command == 'S') {
        stopMotor();
      }
    }
  }

  // Automatic stop if communication is lost
  if (millis() - lastCommandTime >= TIMEOUT) {
    requestedState = 'S';
  }

  if (requestedState == 'S') {
    stopMotor();
  }

  else if (requestedState != currentState) {

    // Stop before changing direction
    if (currentState != 'S') {
      stopMotor();
    }

    // Non-blocking direction-change protection
    if (millis() - stoppedAt >= DEAD_TIME) {

      if (requestedState == 'F') {
        forwardMotor();
      }

      else if (requestedState == 'R') {
        reverseMotor();
      }
    }
  }
}
