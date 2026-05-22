# Signal Processing

## How it flows

```
Electrodes → EXG Pill → MAXDUINO ADC → USB Serial → Python → filtered → plotted
```

## Filters I threw at it

Bio-signals are stupidly noisy. Here's what I used:

| Filter | Why | Cutoff |
|--------|-----|--------|
| Moving average | Smooths out random jitter (runs on the board) | 5 samples |
| High-pass | Kills DC drift (baseline wandering around) | 0.5 Hz |
| Low-pass | Blocks muscle noise and general crap | 50 Hz |
| Band-pass | Only keep what I care about | 0.5–50 Hz |

## EEG bands (roughly)

If you have electrodes on your scalp:

| Band | Hz | What's happening |
|------|----|-----------------|
| Delta | 0.5–4 | Deep sleep |
| Theta | 4–8 | Drowsy, zoning out |
| Alpha | 8–13 | Relaxed, eyes shut |
| Beta | 13–30 | Focused, thinking |
| Gamma | 30–50 | Brain doing brain stuff |

Quick test — close your eyes, alpha goes up. Open them, alpha drops. If this works, your setup is probably fine.

## What ruins your signal

- **Blinking** — huge spikes. Toss segments that go beyond 3 standard deviations.
- **Moving** — noise everywhere. Band-pass helps.
- **Power line hum** — 50/60 Hz buzz. Notch filter or ground things better.
- **Drift** — baseline slowly moves. High-pass at 0.5 Hz fixes it.

## Is your signal even usable?

1. Close eyes → alpha should appear
2. Open eyes → alpha should drop
3. Baseline shouldn't drift like crazy
4. Noise floor should be at least 10 dB below signal

## Python functions

### `signal_processing.low_pass(data, cutoff=50, fs=250, order=4)`
Kills high frequency noise.

### `signal_processing.high_pass(data, cutoff=0.5, fs=250, order=4)`
Gets rid of baseline drift.

### `signal_processing.band_pass(data, low=0.5, high=50, fs=250, order=4)`
Band-pass filter. You'll use this the most.

### `signal_processing.compute_fft(data, fs=250)`
Converts signal to frequency domain. Returns (frequencies, magnitudes).

### `signal_processing.band_power(freqs, fft_vals, band)`
Power in a specific frequency band. Useful for alpha/beta/etc measurements.
