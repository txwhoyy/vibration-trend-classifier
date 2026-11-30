# Vibration Trend Classifier — classify a vibration series trend and estimate change onset

[![make.fun · u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/txwhoyy/vibration-trend-classifier/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/txwhoyy/vibration-trend-classifier/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

Given a series of vibration readings, this tool classifies the trend and pinpoints when the change started.

`main.py` reads each `.in` JSON file (`timestamps` + `values`) from the input directory and writes a matching `.out` JSON file with a `label` and an `onset_time`:

- `sustained_rise` — level keeps climbing after the onset
- `step_stable` — level jumps once and then stays flat
- `spike_recovery` — a sharp peak that falls back toward baseline
- `no_change` — no lasting change detected
- `insufficient_data` — too few readings, too short a span, or a possible change too recent to confirm

It uses Python standard library only — no third-party dependencies.

## How it works

Readings are log-scaled and grouped into bins of 5, each bin summarised by its median, which smooths noise; a bin that spikes far above both neighbours is despiked by replacing it with the average of its neighbours. A best-split search over prefix sums then finds the split point whose post-split mean exceeds the pre-split mean the most, and the label follows from how the post-split level behaves. A series is reported as `insufficient_data` when (A) it has fewer than 15 usable readings or spans less than 14 time units, (B) the final readings show a fresh uptick too recent to confirm, or (C) a looser second split search still finds a late rise.

## Run

```bash
python3 main.py
```

By default it reads `/input` and writes `/output`; override with `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`.

Try make.fun: https://make.fun/r/g586rfkm
