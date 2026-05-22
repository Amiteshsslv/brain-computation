#!/usr/bin/env python3
"""Read serial data from EXG Bridge firmware and log to CSV."""
import argparse
import csv
import serial
import time
from datetime import datetime
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="NeuroPlayground Data Acquisition")
    parser.add_argument("--port", default="COM3", help="Serial port")
    parser.add_argument("--baud", type=int, default=115200, help="Baud rate")
    parser.add_argument("--out", default=None, help="Output CSV path")
    args = parser.parse_args()

    out_path = args.out or f"data/session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    Path("data").mkdir(exist_ok=True)

    ser = serial.Serial(args.port, args.baud, timeout=1)
    print(f"Connected to {args.port} @ {args.baud}")

    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp_ms", "raw", "filtered"])
        try:
            while True:
                line = ser.readline().decode("utf-8", errors="replace").strip()
                if line and "," in line:
                    parts = line.split(",")
                    if len(parts) == 3:
                        writer.writerow(parts)
                        f.flush()
                        print(f"\r{parts[0]} ms | raw={parts[1]} | filt={parts[2]}", end="")
        except KeyboardInterrupt:
            print(f"\nSaved to {out_path}")
        finally:
            ser.close()

if __name__ == "__main__":
    main()
