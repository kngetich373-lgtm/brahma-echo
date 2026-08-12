import os
import platform
import subprocess
import sys
from pathlib import Path


_OS = platform.system()


def notify(title: str, message: str, timeout: int = 5) -> bool:
    if _OS == "Windows":
        try:
            from win10toast import ToastNotifier
            ToastNotifier().show_toast(title, message, duration=timeout, threaded=False)
            return True
        except Exception:
            pass
        try:
            subprocess.run(["msg", "*", "/TIME:30", f"{title}: {message}"], shell=True)
            return True
        except Exception:
            pass
        return False

    if _OS == "Darwin":
        try:
            subprocess.run(
                ["osascript", "-e",
                 f'display notification "{message}" with title "{title}"'],
                capture_output=True, timeout=5
            )
            return True
        except Exception:
            return False

    try:
        subprocess.run(
            ["notify-send", title, message, f"--expire-time={timeout * 1000}"],
            capture_output=True, timeout=5
        )
        return True
    except Exception:
        pass

    try:
        import plyer
        plyer.notification.notify(title=title, message=message, timeout=timeout)
        return True
    except Exception:
        pass

    return False
