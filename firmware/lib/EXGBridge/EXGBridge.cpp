#include "EXGBridge.h"

EXGBridge::EXGBridge(uint8_t pin, uint16_t sampleRate) {
  _pin = pin;
  _sampleRate = sampleRate;
  _baseline = 0;
  _idx = 0;
  memset(_buffer, 0, sizeof(_buffer));
}

void EXGBridge::begin() {
  pinMode(_pin, INPUT);
}

int EXGBridge::readRaw() {
  return analogRead(_pin);
}

int EXGBridge::_lowPassFilter(int value) {
  _buffer[_idx] = value;
  _idx = (_idx + 1) % WINDOW;
  long sum = 0;
  for (int i = 0; i < WINDOW; i++) sum += _buffer[i];
  return sum / WINDOW;
}

int EXGBridge::readFiltered() {
  return _lowPassFilter(readRaw());
}

void EXGBridge::calibrate(int samples) {
  long sum = 0;
  for (int i = 0; i < samples; i++) {
    sum += readFiltered();
    delay(10);
  }
  _baseline = sum / samples;
}

int EXGBridge::baseline() {
  return _baseline;
}

void EXGBridge::setSampleRate(uint16_t rate) {
  _sampleRate = rate;
}

void EXGBridge::streamSerial() {
  unsigned long ts = millis();
  int raw = readRaw();
  int filtered = readFiltered() - _baseline;
  Serial.print(ts);
  Serial.print(",");
  Serial.print(raw);
  Serial.print(",");
  Serial.println(filtered);
  delay(1000 / _sampleRate);
}
