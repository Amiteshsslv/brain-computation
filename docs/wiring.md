# Wiring Guide

## BIOAMP EXG Pill → SIPEED MAXDUINO

```
EXG Pill       MAXDUINO
─────────────────────────
VCC      →     3.3V
GND      →     GND
OUT      →     A0 (GPIO 26 on Maixduino)
```

### Notes

- Use shielded cables for the electrode leads to reduce noise.
- Keep the EXG Pill as close to the MAXDUINO as possible.
- For EEG: place electrodes at O1/O2 (occipital) with reference at A1/A2 (earlobe).
- For EMG: place electrodes on the muscle belly with a reference nearby.
- The EXG Pill outputs an analog voltage proportional to the measured bio-signal.
- The MAXDUINO's ADC reads this voltage and streams it over Serial.
