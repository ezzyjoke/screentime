import win32gui
import win32process
import psutil

def get_active_window():
    hwnd = win32gui.GetForegroundWindow()
    _, pid = win32process.GetWindowThreadProcessId(hwnd)

    try:
        process = psutil.Process(pid)
        app = process.name()
    except:
        app = "Unknown"

    title = win32gui.GetWindowText(hwnd)
    return app, title
