"""Start Vivpro: ``python run_vivpro.py``, or a double-click on ``Vivpro.bat``.

This file stays small on purpose. It makes sure that the right Python and the packages are there, says so in plain words
when they are not, and hands over to :mod:`ui.app`.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NEEDED = ("PySide6", "numpy", "cryptography", "psutil", "comtypes", "pynput", "mss", "PIL", "rapidfuzz")
RELAUNCHED = "VIVPRO_RELAUNCHED"


def arguments(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="run_vivpro.py", description="Vivpro, a desktop assistant for Windows.")
    parser.add_argument("--version", action="store_true", help="print the version")
    parser.add_argument("--doctor", action="store_true", help="check this installation and print a report")
    parser.add_argument("--deep", action="store_true", help="with --doctor: also load the picture model")
    parser.add_argument("--json", action="store_true", help="with --doctor: print JSON")
    parser.add_argument("--start-hidden", action="store_true", help="start with only the tray icon")
    parser.add_argument("--no-voice", action="store_true", help="start without microphone and voice")
    parser.add_argument("--no-input", action="store_true", help="watch-only: never use the mouse or keyboard")
    parser.add_argument("--reset-onboarding", action="store_true", help="show the first-run setup again")
    parser.add_argument("--quit", action="store_true", help="close the Vivpro that is running")
    parser.add_argument("--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"), default="", help="how much goes into the log")
    return parser.parse_args(argv)


def missing_packages(names: tuple[str, ...] = NEEDED) -> list[str]:
    return [name for name in names if importlib.util.find_spec(name) is None]


def better_python(current: str, wanted: Path | None, already: bool) -> Path | None:
    """The interpreter of Vivpro's own environment, when this one is another."""
    if wanted is None or already:
        return None
    here = Path(current).resolve()
    if here.parent == wanted.resolve().parent:
        return None
    windowless = wanted.with_name("pythonw.exe")
    return windowless if here.name.lower() == "pythonw.exe" and windowless.exists() else wanted



def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    options = arguments(argv)
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    if sys.platform != "win32":
        print("Vivpro runs on Windows 10 and 11.", file=sys.stderr)
        return 2
    from core import __version__, paths

    if options.version:
        print(f"Vivpro {__version__}")
        return 0
    python = better_python(sys.executable, paths.venv_python(), os.environ.get(RELAUNCHED) == "1")
    if python is not None:
        return subprocess.call([str(python), str(Path(__file__).resolve()), *argv], env={**os.environ, RELAUNCHED: "1"})
    if missing_packages():
        from core.win32 import message_box

        words = "Some parts of Vivpro are not installed yet.\n\nRun setup.bat first (double-click it in the Vivpro folder)."
        if sys.stderr is not None:
            print(words, file=sys.stderr)
        message_box(words)                                          # there may be no console
        return 2
    if options.doctor:
        from core.doctor import main as doctor

        return doctor([*(["--deep"] if options.deep else []), *(["--json"] if options.json else [])])
    from ui.app import Options, run

    return run(Options(start_hidden=options.start_hidden, voice=not options.no_voice, control=not options.no_input,
                       reset_onboarding=options.reset_onboarding, log_level=options.log_level, quit_running=options.quit))


if __name__ == "__main__":
    sys.exit(main())
