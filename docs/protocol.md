# Serial Protocol — How the Board Talks to Your Computer

## Data format

The MAXDUINO sends data over USB Serial at 115200 baud, one line per sample:

```
timestamp_ms,raw_adc_value,filtered_value
```

### What that looks like in practice

```
1572,2048,2050
1576,2052,2051
1580,2044,2048
```

Each line has three things:

- **timestamp_ms** — milliseconds since the board booted up (from `millis()`)
- **raw_adc_value** — the direct ADC reading, usually between 0 and 4095
- **filtered_value** — after the onboard moving-average filter smooths it out (on the Python side, baseline gets subtracted too)

## Commands you can send (planned)

These aren't implemented in the firmware yet, but the plan is to let the Python side send commands back:

| What | How to send it | What it does |
|------|---------------|-------------|
| Change rate | `RATE,{hz}\n` | Set sample rate |
| Calibrate | `CAL\n` | Re-calibrate the baseline |
| Status | `STATUS\n` | Print current settings |

## A few notes

- Baud rate is 115200 by default, but you can change it in both the firmware and Python config
- No flow control — the board just streams continuously
- One CSV row per sample, always
- Default sample rate is 250 Hz (that's 250 readings per second)
