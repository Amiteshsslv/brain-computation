# Getting Started with NeuroPlayground

## What You Need

- BIOAMP EXG Pill sensor
- SIPEED MAXDUINO (or any Arduino-compatible board with analog input)
- 3-lead electrode cable + electrodes
- USB cable for flashing
- Jumper wires

## Step 1: Wiring

Connect the EXG Pill to your MAXDUINO as described in [wiring.md](wiring.md).

## Step 2: Flash the Firmware

### Using Arduino IDE

1. Open `firmware/exg_bridge/exg_bridge.ino` in Arduino IDE
2. Select your board (SIPEED MAIXDUINO or appropriate board)
3. Select the correct COM port
4. Click Upload

### Using PlatformIO

1. Open a terminal in the project root
2. Navigate to the firmware directory:
   ```
   cd firmware/exg_bridge
   ```
3. Build and upload:
   ```
   pio run --target upload
   ```

## Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Run Data Acquisition

```bash
python python/data_acquisition.py --port COM3 --baud 115200
```

This will start logging raw and filtered signal data to a CSV file.

## Step 5: Real-time Visualization

```bash
python python/visualization.py
```

This opens a live plot showing the filtered signal and frequency spectrum.

## Signal Processing Examples

```python
from python.signal_processing import band_pass, compute_fft, band_power, EEG_BANDS
import numpy as np

# Load your data
data = np.loadtxt("data/session.csv", delimiter=",", skiprows=1)
filtered = band_pass(data[:, 2], low=0.5, high=50, fs=250)

# Compute frequency spectrum
freqs, fft_vals = compute_fft(filtered, fs=250)

# Get alpha band power (8-13 Hz)
alpha_power = band_power(freqs, fft_vals, EEG_BANDS["alpha"])
print(f"Alpha power: {alpha_power:.4f}")
```

## Project Structure Reference

```
neuroplayground/
├── firmware/
│   ├── exg_bridge/
│   │   └── exg_bridge.ino        # Main firmware sketch
│   └── lib/
│       └── EXGBridge/            # Reusable C++ library
│           ├── EXGBridge.h
│           └── EXGBridge.cpp
├── python/
│   ├── config.py                 # Serial & plot configuration
│   ├── data_acquisition.py       # Serial reader & CSV logger
│   ├── signal_processing.py      # Filters, FFT, band power
│   └── visualization.py          # Real-time matplotlib plots
├── docs/
│   ├── wiring.md                 # Hardware pinout guide
│   └── getting-started.md        # This file
├── data/                         # Captured signal recordings
├── requirements.txt
├── .gitignore
└── README.md
```
