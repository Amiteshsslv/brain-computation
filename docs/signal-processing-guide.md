# Signal Processing — Making Sense of the Noise

## How data flows

```
EXG Pill (electrodes) → MAXDUINO (ADC) → Serial (USB) → Python → filter → analyze → plot
```

## Filters I'm using

Biological signals are noisy. Like, really noisy. Here's what I throw at them to clean them up:

| Filter | What it does | Cutoff |
|--------|-------------|--------|
| Moving average | Smooths out jitter (runs on the board itself) | Window of 5 samples |
| High-pass | Kills DC drift (that slow wandering baseline) | 0.5 Hz |
| Low-pass | Blocks muscle noise and high-frequency junk | 50 Hz |
| Band-pass | Only lets through the frequencies I care about | 0.5–50 Hz |

## EEG frequency bands

If you're recording from the scalp, different mental states show up at different frequencies:

| Band | Freq | What it means |
|------|------|---------------|
| Delta | 0.5–4 Hz | Deep sleep |
| Theta | 4–8 Hz | Drowsy, meditative |
| Alpha | 8–13 Hz | Relaxed, eyes closed |
| Beta | 13–30 Hz | Focused, thinking |
| Gamma | 30–50 Hz | High-level processing |

The classic demo: close your eyes and alpha power goes up. Open them, it drops. That's how you know your setup is actually working.

## Things that mess up your signal

- **Blinking** — huge spikes in frontal electrodes. Solution: throw out segments that go beyond ±3 standard deviations.
- **Moving** — broad noise across all frequencies. Solution: band-pass filter.
- **Power line hum** — that 50/60 Hz buzz. Solution: notch filter or better grounding.
- **DC drift** — the baseline slowly floats around. Solution: high-pass filter at 0.5 Hz.

## How to tell if your signal is any good

1. Close your eyes — you should see alpha (8–13 Hz) show up clearly
2. Open your eyes — alpha should drop
3. The baseline should not drift wildly
4. The noise floor should be at least 10 dB below your signal

## Python functions you'll use

### `signal_processing.low_pass(data, cutoff=50, fs=250, order=4)`
Smooths out high-frequency noise.

### `signal_processing.high_pass(data, cutoff=0.5, fs=250, order=4)`
Removes slow drift from the signal.

### `signal_processing.band_pass(data, low=0.5, high=50, fs=250, order=4)`
Lets through only the frequencies you care about. This is the one you'll use most.

### `signal_processing.compute_fft(data, fs=250)`
Turns your time-domain signal into a frequency spectrum. Returns (frequencies, magnitudes).

### `signal_processing.band_power(freqs, fft_vals, band)`
Tells you how much power is in a specific frequency band. Good for measuring alpha, beta, etc.
