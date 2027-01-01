import datetime
# import zoneinfo
import tzlocal
import os
import subprocess
option = input("Enter what you want to do (1 for push/ 2 for add, commit & push): ")
# Open and Sellect File
file_path = input("Enter the file path: ")
if option == "1":
    subprocess.run(["git", "push"], cwd=file_path)
elif option == "2":
    #print("cd" + " \""+ file_path + "\"")
    subprocess.run(["powershell.exe", "ls"], cwd=file_path)
    subprocess.run(["git", "status"], cwd=file_path)

    #get the current date and time
    current_time = datetime.datetime.now().astimezone(tzlocal.get_localzone())
    timezone = current_time.strftime("%Z" + "%z") [:-2]
    time_commit = current_time.strftime("%m-%d-%Y" " at "+"%H:%M:%S") + " (" + timezone + ")"

    #add and commit changes
    subprocess.run(["git", "add", "."], cwd=file_path)
    subprocess.run(["git", "commit", "-m", time_commit], cwd=file_path)


    pushdecision = input("Do you want to push the changes? (y/n): ")
    if pushdecision.lower() == "y": 
        subprocess.run(["git", "push"], cwd=file_path)
else:  
    print("Invalid option selected.")
    