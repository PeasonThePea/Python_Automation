from pynput.keyboard import Key, Controller
import subprocess
import time
import pyautogui



import wmi
c = wmi.WMI()

flag = 0
for service in c.Win32_Process():
    if "WindowsTerminal.exe" == service.Name:
        print("Application is running")
        flag = 1
        break
if flag == 0:
    print("Application is not running")
    
keyboard = Controller()
if flag == 0:
    subprocess.run('wt', shell=True)
else:
    keyboard.press(Key.cmd)
    keyboard.press("3")
    keyboard.release(Key.cmd)
    keyboard.release("3")

    time.sleep(1)
    keyboard.press(Key.ctrl)
    keyboard.press(Key.shift)
    keyboard.press("t")
    keyboard.release(Key.ctrl)
    keyboard.release(Key.shift)
    keyboard.release("t")

time.sleep(1)
pyautogui.write("ssh peason@homeserver")
keyboard.press(Key.enter)
keyboard.release(Key.enter)
time.sleep(2)
pyautogui.write("Ngocbao220308!")
keyboard.press(Key.enter)
keyboard.release(Key.enter)