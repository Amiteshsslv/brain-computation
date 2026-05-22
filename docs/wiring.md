# Wiring

## EXG Pill → MAXDUINO

```
EXG Pill       MAXDUINO
─────────────────────────
VCC      →     3.3V
GND      →     GND
OUT      →     A0 (GPIO 26 on Maixduino)
```

## Few things I learned

- Use shielded cables for electrodes or you'll pick up everything in the room
- Keep the EXG Pill close to the board
- For EEG: O1/O2 positions on the back of the head, reference on earlobe
- For EMG: anywhere on a muscle belly, reference nearby
- EXG Pill outputs analog voltage proportional to the signal
- MAXDUINO's ADC converts it and sends over Serial
