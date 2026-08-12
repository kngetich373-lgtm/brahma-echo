import os
import platform
import subprocess
from pathlib import Path

_OS = platform.system()


def create_desktop_shortcut() -> None:
    if _OS != "Linux":
        return

    desktop_dir = Path.home() / ".local" / "share" / "applications"
    desktop_dir.mkdir(parents=True, exist_ok=True)

    base_dir = Path(__file__).resolve().parent.parent
    icon_path = base_dir / "assets" / "Brahma_Lite_Logo.png"
    icon_str = str(icon_path) if icon_path.exists() else ""

    desktop_entry = f"""[Desktop Entry]
Type=Application
Name=Brahma Echo
Comment=Open-source desktop AI assistant
Exec={base_dir / 'main.py'}
Icon={icon_str}
Terminal=false
StartupNotify=true
Categories=Utility;ArtificialIntelligence;
"""

    entry_path = desktop_dir / "brahma-echo.desktop"
    try:
        entry_path.write_text(desktop_entry, encoding="utf-8")
        entry_path.chmod(0o755)
    except Exception:
        pass


def get_startup_log_path() -> Path:
    if _OS == "Windows":
        return Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "Brahma Echo" / "startup.log"
    return Path(os.environ.get("XDG_STATE_HOME", str(Path.home() / ".local" / "state"))) / "brahma-echo" / "startup.log"


def ensure_xdg_autostart() -> None:
    if _OS != "Linux":
        return
    autostart_dir = Path.home() / ".config" / "autostart"
    autostart_dir.mkdir(parents=True, exist_ok=True)
    base_dir = Path(__file__).resolve().parent.parent
    desktop_file = base_dir / "platform_utils" / "brahma-echo.desktop"
    if not desktop_file.exists():
        return
    link = autostart_dir / "brahma-echo.desktop"
    try:
        if not link.exists():
            link.symlink_to(desktop_file)
    except Exception:
        pass
