#!/usr/bin/env python3
"""Signal processing utilities for EEG/bio-signal data."""
import numpy as np
from scipy import signal as sp_signal

def low_pass(data, cutoff=50, fs=250, order=4):
    nyq = 0.5 * fs
    normal_cutoff = cutoff / nyq
    b, a = sp_signal.butter(order, normal_cutoff, btype="low", analog=False)
    return sp_signal.filtfilt(b, a, data)

def high_pass(data, cutoff=0.5, fs=250, order=4):
    nyq = 0.5 * fs
    normal_cutoff = cutoff / nyq
    b, a = sp_signal.butter(order, normal_cutoff, btype="high", analog=False)
    return sp_signal.filtfilt(b, a, data)

def band_pass(data, low=0.5, high=50, fs=250, order=4):
    nyq = 0.5 * fs
    b, a = sp_signal.butter(order, [low / nyq, high / nyq], btype="band")
    return sp_signal.filtfilt(b, a, data)

def compute_fft(data, fs=250):
    n = len(data)
    freqs = np.fft.rfftfreq(n, d=1/fs)
    fft_vals = np.abs(np.fft.rfft(data)) / n
    return freqs, fft_vals

def band_power(freqs, fft_vals, band):
    idx = np.where((freqs >= band[0]) & (freqs <= band[1]))
    return np.sum(fft_vals[idx]) if idx[0].size > 0 else 0.0

EEG_BANDS = {
    "delta": (0.5, 4),
    "theta": (4, 8),
    "alpha": (8, 13),
    "beta":  (13, 30),
    "gamma": (30, 50),
}
