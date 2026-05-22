# NeuroPlayground

> Messing around with brain signals using a BIOAMP EXG Pill and a SIPEED MAXDUINO.  
> ⚠️ Old project — my original hardware prototype is long dead. This is the code skeleton I had at the time.

I was curious about how biological signals work — EEG, EMG, the whole idea of reading what your body is doing electrically and turning that into data a computer can understand. This project was my playground for that.

It's not a polished product. It's a learning diary in code form. I was figuring out signal acquisition, filtering out noise, and slowly making sense of the blips on the screen. The prototype is gone now, but the code structure is here in case someone wants to pick up where I left off.

## What's inside

```
neuroplayground/
├── firmware/
│   ├── exg_bridge/          # Arduino sketch that reads the EXG Pill
│   └── lib/EXGBridge/       # Small C++ library I built for cleaner code
├── python/
│   ├── data_acquisition.py  # Grabs serial data and saves it to CSV
│   ├── signal_processing.py # Trying to make sense of the noise (filters, FFT)
│   └── visualization.py     # Real-time plots so I can actually see what's happening
├── data/                    # Recorded sessions live here
├── docs/                    # Wiring guide, signal basics, protocol notes
└── requirements.txt
```

## Hardware I'm using

| Thing | What it does |
|-------|-------------|
| BIOAMP EXG Pill | Reads bio-signals (EEG/EMG/ECG) from electrodes |
| SIPEED MAXDUINO | RISC-V board that reads the EXG Pill and talks to my computer |
| 3-lead electrode cable | Sticks to your head (or arm) and picks up signals |

## Quick start

**1. Flash the board** — Open `firmware/exg_bridge/` in Arduino IDE or PlatformIO and upload it to the MAXDUINO.

**2. Install Python stuff** — `pip install -r requirements.txt`

**3. Start reading data** — `python python/data_acquisition.py --port COM3 --baud 115200`

**4. See it live** — `python python/visualization.py` opens a real-time plot.

## Status

⚠️ **Archived project.** The original prototype (BIOAMP EXG Pill + MAXDUINO) broke a while ago. The code and docs are what's left — a basic BCI experimentation framework. If you have the hardware, you can still use this to get started with bio-signal reading. I just can't test it anymore.

## Where I got to

Before the hardware died, I could reliably read signals, filter out the worst of the noise, and see frequency patterns on a graph. Next steps would have been better artifact rejection and maybe training something simple to detect blinks or alpha waves.
