# Serial Protocol

## How the board talks to the PC

MAXDUINO sends CSV over USB Serial at 115200 baud. One line per sample:

```
timestamp_ms,raw_adc_value,filtered_value
```

Example:

```
1572,2048,2050
1576,2052,2051
1580,2044,2048
```

Three columns:
- **timestamp_ms** — milliseconds since boot (millis())
- **raw_adc_value** — straight from ADC, usually 0–4095
- **filtered_value** — after the onboard moving average (Python also does baseline correction)

## Commands (never finished)

Was gonna let Python send commands back to the board but never got around to implementing it properly:

| What | Format | Would do |
|------|--------|----------|
| Change rate | `RATE,{hz}\n` | Set sample rate |
| Calibrate | `CAL\n` | Reset baseline |
| Status | `STATUS\n` | Print settings |

## Notes

- Default baud: 115200 (changeable in firmware + Python)
- No flow control, board just streams
- One CSV row per reading
- Default sample rate: 250 Hz
