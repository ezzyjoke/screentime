import time
from Window_tracker import get_active_window
from logger import log_activity
from summary import generate_summary

last_app, last_title = get_active_window()
start_time = time.time()

print("Activity Tracker running... CTRL+C to stop")

try:
    while True:
        time.sleep(1)

        app, title = get_active_window()

        if app != last_app or title != last_title:
            duration = time.time() - start_time
            log_activity(last_app, last_title, duration)

            last_app, last_title = app, title
            start_time = time.time()

except KeyboardInterrupt:
    print("\nGenerating AI summary...\n")
    summary = generate_summary()

    print(" RAW STATS")
    for k, v in summary["raw_stats"].items():
        print(f"{k}: {v}")


