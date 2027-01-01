import datetime
import tzlocal
import subprocess
import sys

while True:
    option = input("Enter what you want to do (1 for push/ 2 for add, auto commit & push/ 3 for add and commit chosed command/ 4 for exit): ")
    if option == "4":
        sys.exit()
    if option != "1" and option != "2" and option != "3":
        print("Invalid option selected.")
        continue
    else: break

# Open and Sellect File
file_path = input("Enter the file path: ")

if option == "1":
    subprocess.run(["git", "push", "--set-upstream", "origin", "main"], cwd=file_path)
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
        subprocess.run(["git", "push", "--set-upstream", "origin", "main" ], cwd=file_path)
elif option == "3":
    subprocess.run(["git", "add", "."], cwd=file_path)
    commit_message = input("Enter a commit message: ")
    subprocess.run(["git", "commit", "-m", commit_message], cwd=file_path)
else:
    print("How did we get here?") 