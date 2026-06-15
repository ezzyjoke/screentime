# Activity Tracker

Lightweight activity tracker that logs active window usage and generates summaries.

## Overview
- `main.py`: Console-based activity tracker that logs active window/application usage.
- `main_tray.py`: System-tray version that runs in the background with a tray icon.
- `logger.py`, `Window_tracker.py`, `summary.py`, `show_summary.py`: helpers for logging, window detection, and summarization.
- `config.py`: Configure app lists (e.g. `PRODUCTIVE_APPS`, `DISTRACTING_APPS`).

## Requirements
- Python 3.8+ recommended
- Optional dependencies (install if you use the tray app):

```bash
pip install pystray pillow
```

(If your environment requires other packages for `Window_tracker` or summarization, install them as needed.)

## Run
- Run the console tracker:

```bash
python main.py
```

- Run the tray app:

```bash
python main_tray.py
```

## Configuration
Edit `config.py` to set `PRODUCTIVE_APPS` and `DISTRACTING_APPS` lists to match your environment.

## Notes
- The project logs activity to `Data/activity_log.json` by default.
- To generate a human-readable summary, run the summary script or stop the tracker (Ctrl+C) which will print the summary.

