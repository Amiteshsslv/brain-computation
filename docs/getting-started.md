# Getting Started

## Stuff you need

- BIOAMP EXG Pill (the sensor)
- SIPEED MAXDUINO (or any Arduino with an analog pin)
- Electrode cable + 3 electrodes
- USB cable
- Some jumper wires

## 1. Wire it

Check [wiring.md](wiring.md). It's literally 4 wires, nothing complicated.

## 2. Flash the firmware

### Arduino IDE way

Open `firmware/exg_bridge/exg_bridge.ino`, pick your board, pick the COM port, click upload. Standard stuff.

### PlatformIO way

```bash
cd firmware/exg_bridge
pio run --target upload
```

## 3. Install Python stuff

```bash
pip install -r requirements.txt
```

## 4. Start recording

```bash
python python/data_acquisition.py --port COM3 --baud 115200
```

You'll see numbers scrolling — timestamp, raw ADC value, filtered value. It saves everything to a CSV automatically.

## 5. See the signal

```bash
python python/visualization.py
```

Two plots show up — signal over time on top, frequency spectrum on bottom. Watching your own muscle twitches or brainwaves show up on screen is kind of satisfying ngl.

## Messing with recorded data

```python
from python.signal_processing import band_pass, compute_fft, band_power, EEG_BANDS
import numpy as np

data = np.loadtxt("data/session.csv", delimiter=",", skiprows=1)
filtered = band_pass(data[:, 2], low=0.5, high=50, fs=250)

# Check frequency content
freqs, fft_vals = compute_fft(filtered, fs=250)

# How much alpha (relaxed state) is in there?
alpha = band_power(freqs, fft_vals, EEG_BANDS["alpha"])
print(f"Alpha power: {alpha:.4f}")
```

## Project layout

```
neuroplayground/
├── firmware/
│   ├── exg_bridge/exg_bridge.ino     # The firmware
│   └── lib/EXGBridge/                # C++ lib for reading EXG
├── python/
│   ├── config.py                     # Settings
│   ├── data_acquisition.py           # Serial logger
│   ├── signal_processing.py          # Filters and FFT
│   └── visualization.py              # Live plots
├── docs/
├── data/
├── requirements.txt
└── README.md
```
