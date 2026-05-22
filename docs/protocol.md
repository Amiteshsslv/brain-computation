# Serial Protocol

## Data Format

The firmware streams data over USB Serial at 115200 baud in CSV format:

```
timestamp_ms,raw_adc_value,filtered_value
```

### Example Output

```
1572,2048,2050
1576,2052,2051
1580,2044,2048
```

- **timestamp_ms**: Milliseconds since board boot (from `millis()`)
- **raw_adc_value**: Direct ADC reading (0–4095 on 12-bit ADC)
- **filtered_value**: After onboard moving-average filter (baseline-corrected on the Python side)

## Configuration Commands (Future)

These can be sent from the Python side to the firmware:

| Command | Format | Description |
|---------|--------|-------------|
| Set rate | `RATE,{hz}\n` | Change sample rate |
| Calibrate | `CAL\n` | Trigger baseline calibration |
| Status | `STATUS\n` | Print current config |

## Notes

- Baud rate: 115200 (configurable in both firmware and Python)
- No flow control
- One CSV row per sample
- Default sample rate: 250 Hz
