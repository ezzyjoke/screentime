import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

import threading
import time
import subprocess
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
from logger import log_activity
from Window_tracker import get_active_window
from summary import generate_summary


def tracker_loop():
    last_app, last_title = get_active_window()
    start_time = time.time()

    while running[0]:
        time.sleep(1)

        app, title = get_active_window()
        if app != last_app or title != last_title:
            duration = time.time() - start_time
            log_activity(last_app, last_title, duration)

            last_app, last_title = app, title
            start_time = time.time()

    duration = time.time() - start_time
    log_activity(last_app, last_title, duration)


def show_summary(icon, item):
    summary = generate_summary()
    print("RAW STATS:", summary.get("raw_stats", {}))


def exit_and_show_summary(icon, item):
    running[0] = False
    icon.stop()

    python_exe = sys.executable
    summary_script = os.path.join(BASE_DIR, "show_summary.py")

    subprocess.Popen(
        [python_exe, summary_script],
        cwd=BASE_DIR,
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )


def create_image():
    img = Image.new('RGB', (64, 64), color='black')
    d = ImageDraw.Draw(img)
    d.rectangle([16, 16, 48, 48], fill="white")
    return img


running = [True]

threading.Thread(target=tracker_loop, daemon=True).start()

icon = pystray.Icon(
    "Activity Tracker",
    create_image(),
    "Activity Tracker",
    menu=pystray.Menu(
        item("Show Summary", show_summary),
        item("Exit", exit_and_show_summary)
    )
)

icon.run()
