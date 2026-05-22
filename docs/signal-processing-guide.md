# Signal Processing Guide

## Understanding the Pipeline

```
EXG Pill → MAXDUINO ADC → Serial → Python → Filter → Analyze → Visualize
```

## Filtering

Biological signals are noisy. The processing pipeline applies:

| Filter | Purpose | Typical Cutoff |
|--------|---------|----------------|
| Moving Average | Remove high-frequency noise (firmware) | Window size 5 |
| High-pass | Remove DC offset and drift | 0.5 Hz |
| Low-pass | Remove muscle noise and aliasing | 50 Hz |
| Band-pass | Isolate specific frequency band | 0.5–50 Hz |

## EEG Frequency Bands

| Band | Frequency | Associated With |
|------|-----------|----------------|
| Delta | 0.5–4 Hz | Deep sleep |
| Theta | 4–8 Hz | Drowsiness, meditation |
| Alpha | 8–13 Hz | Relaxed, eyes closed |
| Beta | 13–30 Hz | Active thinking, focus |
| Gamma | 30–50 Hz | High-level cognition |

## Artifact Rejection

Common artifacts and how to handle them:

- **Blinking**: Large spike in frontal electrodes — discard segments exceeding ±3σ
- **Movement**: Broad-spectrum noise — apply band-pass filter
- **50/60 Hz hum**: Use notch filter or ensure proper electrode grounding
- **DC drift**: Apply high-pass filter at 0.5 Hz

## Measuring Signal Quality

A good EEG signal should show:
1. Clear alpha rhythm (8–13 Hz) when eyes are closed
2. Alpha suppression when eyes open
3. Stable baseline with no sudden drift
4. Noise floor at least 10 dB below signal power

## Python API Reference

### `signal_processing.low_pass(data, cutoff=50, fs=250, order=4)`
Apply a low-pass Butterworth filter.

### `signal_processing.high_pass(data, cutoff=0.5, fs=250, order=4)`
Apply a high-pass Butterworth filter.

### `signal_processing.band_pass(data, low=0.5, high=50, fs=250, order=4)`
Apply a band-pass Butterworth filter (recommended for most use cases).

### `signal_processing.compute_fft(data, fs=250)`
Compute the FFT of a signal segment. Returns (frequencies, magnitudes).

### `signal_processing.band_power(freqs, fft_vals, band)`
Compute the total power in a frequency band.
