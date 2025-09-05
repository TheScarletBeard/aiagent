from pathlib import Path
import os
import sys, subprocess


def run_python_file(working_directory, file_path, args=[]):
    work_dir = Path(working_directory).resolve()
    target = (work_dir / file_path).resolve()

    try:
        target.relative_to(work_dir)
    except ValueError:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'


    if not target.exists():
        return f'Error: File "{file_path}" not found.'

    if not target.name.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    cmd = [sys.executable, str(target), *args]

    try :
        completed = subprocess.run(
            cmd,
            cwd=str(work_dir),
            capture_output=True,
            text=True,
            timeout=30,
        )
    except Exception as e:
        return f"Error: executing Python file: {e}"

    stdout = completed.stdout or ""
    stderr = completed.stderr or ""

    if not stdout and not stderr:
        return "No output produced."

    parts = []
    parts.append(f"STDOUT: {stdout}".rstrip())
    parts.append(f"STDERR: {stderr}".rstrip())
    if completed.returncode != 0:
        parts.append(f"Process exited with code {completed.returncode}")

    return "\n".join(parts)