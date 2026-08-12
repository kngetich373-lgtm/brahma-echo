import os
import platform
import subprocess
import tempfile
import uuid
from pathlib import Path

_OS = platform.system()


def speak(text: str) -> bool:
    text = (text or "").strip()
    if not text:
        return False

    if _OS == "Windows":
        try:
            import edge_tts
            audio_path = os.path.join(tempfile.gettempdir(), f"brahma_edge_tts_{uuid.uuid4().hex}.mp3")
            communicator = edge_tts.Communicate(text, voice="en-US-GuyNeural")
            communicator.save_sync(audio_path)
            try:
                import ctypes
                player_alias = f"brahma_tts_{uuid.uuid4().hex}"
                ctypes.windll.winmm.mciSendStringW(
                    f'open "{audio_path}" type mpegvideo alias {player_alias}',
                    None, 0, None
                )
                ctypes.windll.winmm.mciSendStringW(
                    f"play {player_alias} wait",
                    None, 0, None
                )
                ctypes.windll.winmm.mciSendStringW(f"close {player_alias}", None, 0, None)
            except Exception:
                subprocess.run(["cmd", "/c", "start", "/wait", audio_path], shell=True)
            try:
                os.remove(audio_path)
            except Exception:
                pass
            return True
        except Exception:
            return False

    if _OS == "Darwin":
        try:
            subprocess.run(["say", text], capture_output=True, timeout=30)
            return True
        except Exception:
            return False

    try:
        from gtts import gTTS
        audio_path = os.path.join(tempfile.gettempdir(), f"brahma_tts_{uuid.uuid4().hex}.mp3")
        tts = gTTS(text=text, lang="en", slow=False)
        tts.save(audio_path)
        try:
            subprocess.run(["mpv", "--no-video", audio_path], capture_output=True, timeout=30)
        except Exception:
            try:
                subprocess.run(["ffplay", "-nodisp", "-autoexit", audio_path], capture_output=True, timeout=30)
            except Exception:
                subprocess.run(["xdg-open", audio_path], capture_output=True)
        try:
            os.remove(audio_path)
        except Exception:
            pass
        return True
    except Exception:
        pass

    try:
        subprocess.run(["espeak-ng", text], capture_output=True, timeout=30)
        return True
    except Exception:
        pass

    try:
        subprocess.run(["espeak", text], capture_output=True, timeout=30)
        return True
    except Exception:
        pass

    try:
        subprocess.run(["pico2wave", "-w", "/tmp/brahma_tts.wav", text], capture_output=True, timeout=10)
        subprocess.run(["aplay", "/tmp/brahma_tts.wav"], capture_output=True, timeout=10)
        return True
    except Exception:
        pass

    return False
