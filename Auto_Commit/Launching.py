import subprocess
import sys
from pathlib import Path
script_path = Path(__file__).parent / "Auto_Commit.py"
subprocess.Popen(["wt.exe", sys.executable, str(script_path)])