import subprocess
from pathlib import Path
"""
$WshShell = New-Object -COMObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("$Home\Desktop\ColorPix.lnk")
$Shortcut.TargetPath = "%SystemDrive%\Program Files (x86)\ColorPix\ColorPix.exe"
$Shortcut.Save()
"""
target = Path(input("Enter the path to the file/folder: ").strip('"'))
destination = input("Enter the destination folder (or 'Desktop'): ").strip('"')
shortcut_path = Path(destination) / f"{target.stem}.lnk"
command = (
    f"$WshShell = New-Object -COMObject WScript.Shell; "
    f"$Shortcut = $WshShell.CreateShortcut('{shortcut_path}'); "
    f"$Shortcut.TargetPath = '{target}'; "
    f"$Shortcut.Save()"

) 
subprocess.run(["powershell.exe", "-Command", command])
