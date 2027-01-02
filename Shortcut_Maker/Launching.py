import subprocess
import sys
from pathlib import Path

script_path = Path(__file__).parent / "Shortcut_Maker.py"
subprocess.Popen(["wt.exe", sys.executable, str(script_path)])