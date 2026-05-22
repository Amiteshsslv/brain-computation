#!/usr/bin/env python3
"""Real-time visualization of bio-signal data from serial."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque
import serial
import threading
import time
from config import SERIAL_PORT, BAUD_RATE, SAMPLE_RATE, BUFFER_SECONDS, PLOT_REFRESH_MS

BUFFER_SIZE = SAMPLE_RATE * BUFFER_SECONDS

data_buffer = deque(maxlen=BUFFER_SIZE)
timestamps = deque(maxlen=BUFFER_SIZE)

def serial_reader(port, baud):
    ser = serial.Serial(port, baud, timeout=1)
    time.sleep(2)
    t0 = time.time()
    while True:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if line and "," in line:
            parts = line.split(",")
            if len(parts) == 3:
                try:
                    elapsed = (time.time() - t0) * 1000
                    timestamps.append(elapsed)
                    data_buffer.append(int(parts[2]))
                except ValueError:
                    pass

threading.Thread(target=serial_reader, args=(SERIAL_PORT, BAUD_RATE), daemon=True).start()

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 6))
fig.suptitle("NeuroPlayground — Real-time Signal Monitor")

def animate(frame):
    if not timestamps:
        return

    ts = np.array(timestamps)
    vals = np.array(data_buffer)

    ax1.clear()
    ax1.plot(ts, vals, color="#00E676", linewidth=0.8)
    ax1.set_ylabel("Amplitude")
    ax1.set_title("Filtered Signal")
    ax1.set_xlabel("Time (ms)")

    n = len(vals)
    if n > 10:
        freqs = np.fft.rfftfreq(n, d=1/SAMPLE_RATE)
        fft_vals = np.abs(np.fft.rfft(vals)) / n
        ax2.clear()
        ax2.plot(freqs[:50], fft_vals[:50], color="#7C5CFC", linewidth=0.8)
        ax2.set_xlabel("Frequency (Hz)")
        ax2.set_ylabel("Magnitude")
        ax2.set_title("Frequency Spectrum")

    plt.tight_layout()

ani = animation.FuncAnimation(fig, animate, interval=PLOT_REFRESH_MS)
plt.show()
