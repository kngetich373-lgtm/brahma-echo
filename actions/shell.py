# actions/shell.py
# Kali Linux shell command executor for Brahma Echo

import subprocess
import os


def _run(cmd: str, timeout: int = 120) -> dict:
    """
    Execute a shell command and return structured output.
    """
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=os.path.expanduser("~"),
        )
        return {
            "command": cmd,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "returncode": result.returncode,
            "success": result.returncode == 0,
        }
    except subprocess.TimeoutExpired:
        return {
            "command": cmd,
            "stdout": "",
            "stderr": f"Command timed out after {timeout}s",
            "returncode": -1,
            "success": False,
        }
    except Exception as exc:
        return {
            "command": cmd,
            "stdout": "",
            "stderr": str(exc),
            "returncode": -1,
            "success": False,
        }


def shell(parameters: dict, response=None, player=None, session_memory=None) -> str:
    """
    Execute a Kali Linux shell command and return the result.

    Parameters:
        command (str): The shell command to execute.
        timeout (int): Optional timeout in seconds (default 120).
        capture_output (bool): Whether to capture stdout/stderr (default True).

    Returns:
        str: Formatted output including stdout, stderr, and return code.
    """
    params = parameters or {}
    cmd = str(params.get("command", "")).strip()
    timeout = int(params.get("timeout", 120))
    capture_output = bool(params.get("capture_output", True))

    if not cmd:
        return "No command provided."

    info = _run(cmd, timeout=timeout)

    lines = [f"Shell: {cmd}"]
    if info["success"]:
        lines.append(f"Exit code: {info['returncode']}")
    else:
        lines.append(f"Exit code: {info['returncode']} (failed)")

    if capture_output:
        if info["stdout"]:
            lines.append(f"STDOUT:\n{info['stdout']}")
        if info["stderr"]:
            lines.append(f"STDERR:\n{info['stderr']}")

    return "\n".join(lines)
