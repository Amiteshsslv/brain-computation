# Getting Started

## What you'll need

- **BIOAMP EXG Pill** — the sensor that picks up biological signals
- **SIPEED MAXDUINO** — the brain that reads the sensor and talks to your PC (any Arduino with analog input works too)
- **3-lead electrode cable + electrodes** — these go on your skin
- **USB cable** — to flash the firmware
- **Jumper wires** — for connections

## Step 1: Wire it up

Connect everything as shown in the [wiring guide](wiring.md). It's just four wires — power, ground, and a signal pin.

## Step 2: Flash the firmware

### If you're using Arduino IDE

1. Open `firmware/exg_bridge/exg_bridge.ino`
2. Pick your board (SIPEED MAIXDUINO or whatever you're using)
3. Select the right COM port
4. Hit Upload

### If you're using PlatformIO

```bash
cd firmware/exg_bridge
pio run --target upload
```

## Step 3: Install Python dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Start recording

```bash
python python/data_acquisition.py --port COM3 --baud 115200
```

This'll start logging data to a CSV file. You'll see timestamp, raw value, and filtered value scrolling by.

## Step 5: Watch it live

```bash
python python/visualization.py
```

Two plots pop up — one shows the filtered signal in real time, the other shows the frequency spectrum. It's pretty satisfying to watch your own brainwaves (or muscle twitches) show up as a moving line.

## Playing with the data

```python
from python.signal_processing import band_pass, compute_fft, band_power, EEG_BANDS
import numpy as np

# Load a session
data = np.loadtxt("data/session.csv", delimiter=",", skiprows=1)
filtered = band_pass(data[:, 2], low=0.5, high=50, fs=250)

# See what frequencies are in there
freqs, fft_vals = compute_fft(filtered, fs=250)

# How much alpha (the "eyes closed, relaxed" band) is there?
alpha_power = band_power(freqs, fft_vals, EEG_BANDS["alpha"])
print(f"Alpha power: {alpha_power:.4f}")
```

## Project structure at a glance

```
neuroplayground/
├── firmware/
│   ├── exg_bridge/exg_bridge.ino     # Main firmware
│   └── lib/EXGBridge/                # C++ library for EXG reads + filtering
├── python/
│   ├── config.py                     # Serial port, baud, buffer settings
│   ├── data_acquisition.py           # Reads serial, saves to CSV
│   ├── signal_processing.py          # Filters, FFT, frequency band analysis
│   └── visualization.py              # Real-time matplotlib plots
├── docs/                             # Wiring, protocol, signal processing notes
├── data/                             # Your recorded sessions
├── requirements.txt
├── .gitignore
└── README.md
```
