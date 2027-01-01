import wmi
c = wmi.WMI()
"""
for service in c.Win32_Service():
    print(service.Name, service.State)
"""
flag = 0
for service in c.Win32_Process():
    if "WindowsTerminal.exe" == service.Name:
        print("Application is running")
        flag = 1
        break
if flag == 0:
    print("Application is not running")
#WindowsTerminal.exe
