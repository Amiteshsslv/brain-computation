# NeuroPlayground

> Experimental BCI framework using BIOAMP EXG Pill + SIPEED MAXDUINO.

Exploring how biological signals (EEG, EMG, ECG) can be read, processed, and interpreted using accessible hardware. This is a learning-focused project — understanding signal acquisition, filtering, and basic neural signal processing.

## Project Structure

```
neuroplayground/
├── firmware/
│   ├── exg_bridge/          # Arduino/Maixduino firmware for EXG Pill
│   └── lib/EXGBridge/       # Reusable library for EXG communication
├── python/
│   ├── data_acquisition.py  # Read & log serial data from the board
│   ├── signal_processing.py # Filters, FFT, peak detection
│   └── visualization.py     # Real-time plotting of EEG data
├── data/                    # Captured signal recordings
├── docs/
│   └── wiring.md            # Hardware connections & pinout
└── requirements.txt
```

## Hardware

| Component | Role |
|-----------|------|
| BIOAMP EXG Pill | Analog front-end for bio-signal acquisition (EEG/EMG/ECG) |
| SIPEED MAXDUINO (Maixduino) | RISC-V board with I2S/ADC for reading EXG Pill output |
| Electrodes | 3-lead for basic EEG/EMG capture |

## Getting Started

### 1. Flash Firmware

Open `firmware/exg_bridge/` in Arduino IDE or PlatformIO, set your serial config, and upload to the MAXDUINO.

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Acquisition

```bash
python python/data_acquisition.py --port COM3 --baud 115200
```

## Status

Early experimentation phase. Basic signal reading and visualization working.
