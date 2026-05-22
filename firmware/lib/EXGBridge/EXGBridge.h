#ifndef EXG_BRIDGE_H
#define EXG_BRIDGE_H

#include <Arduino.h>

class EXGBridge {
  public:
    EXGBridge(uint8_t pin, uint16_t sampleRate);
    void begin();
    int readRaw();
    int readFiltered();
    void calibrate(int samples = 100);
    int baseline();
    void setSampleRate(uint16_t rate);
    void streamSerial();

  private:
    uint8_t _pin;
    uint16_t _sampleRate;
    int _baseline;
    int _lowPassFilter(int value);
    static const int WINDOW = 8;
    int _buffer[WINDOW];
    int _idx;
};

#endif
