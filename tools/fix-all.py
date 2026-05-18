# -*- coding: utf-8 -*-
"""Alias : lance la reparation UTF-8 sur tout le site."""
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    script = Path(__file__).parent / "enforce-utf8.py"
    sys.exit(subprocess.call([sys.executable, str(script)]))
