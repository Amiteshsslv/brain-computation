// NeuroPlayground — EXG Bridge Firmware
// Reads analog signals from BIOAMP EXG Pill and streams them over Serial.
// Works with SIPEED MAXDUINO (Maixduino) or any Arduino-compatible board.

#define ANALOG_PIN A0
#define SAMPLE_RATE 250  // Hz
#define BAUD_RATE 115200

// Simple moving average filter
#define WINDOW_SIZE 5
int buffer[WINDOW_SIZE];
int bufIndex = 0;

void setup() {
  Serial.begin(BAUD_RATE);
  pinMode(ANALOG_PIN, INPUT);
  memset(buffer, 0, sizeof(buffer));
}

int lowPassFilter(int raw) {
  buffer[bufIndex] = raw;
  bufIndex = (bufIndex + 1) % WINDOW_SIZE;
  long sum = 0;
  for (int i = 0; i < WINDOW_SIZE; i++) sum += buffer[i];
  return sum / WINDOW_SIZE;
}

void loop() {
  int rawValue = analogRead(ANALOG_PIN);
  int filtered = lowPassFilter(rawValue);

  // Format: timestamp,raw,filtered
  unsigned long ts = millis();
  Serial.print(ts);
  Serial.print(",");
  Serial.print(rawValue);
  Serial.print(",");
  Serial.println(filtered);

  delay(1000 / SAMPLE_RATE);
}
