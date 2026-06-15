import json
import os
from collections import defaultdict
from config import PRODUCTIVE_APPS, DISTRACTING_APPS


def generate_summary():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    log_file = os.path.join(base_dir, "data", "activity_log.json")

    if not os.path.exists(log_file) or os.path.getsize(log_file) == 0:
        return {
            "raw_stats": {},
            "text": "No activity data collected yet."
        }

    with open(log_file, "r") as f:
        data = json.load(f)

    app_time = defaultdict(float)
    for entry in data:
        app_time[entry["app"]] += entry["duration_sec"]

    total = sum(app_time.values())
    productive = sum(t for app, t in app_time.items() if app in PRODUCTIVE_APPS)
    distracting = sum(t for app, t in app_time.items() if app in DISTRACTING_APPS)

    stats = {
        "total_minutes": round(total / 60, 2),
        "productive_minutes": round(productive / 60, 2),
        "distracting_minutes": round(distracting / 60, 2),
        "top_apps": sorted(app_time.items(), key=lambda x: x[1], reverse=True)[:5]
    }


    if total == 0:
        text = "No usage detected."
    else:
        ratio = productive / total if total else 0

        if ratio >= 0.7:
            text = "You were highly productive. Keep the same workflow."
        elif ratio >= 0.4:
            text = "Decent productivity, but distractions can be reduced."
        else:
            text = "High distraction time detected. Consider limiting non-work apps."

    return {
        "raw_stats": stats,
        "text": text
    }
