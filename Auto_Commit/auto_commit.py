import datetime
import tzlocal
import subprocess
import sys

while True:
    option = input("0. for checking git status\n1. for push\n2. for add, auto commit & push\n3. for add and commit chosed command\n"
        "4. add changes to previous commit\nfirst for the first time pushing\nexit for exit\nEnter Your Choice: ")
    if option == "exit":
        sys.exit()
    if option != "0" and option != "1" and option != "2" and option != "3" and option != "4" and option != "first":
        print("Invalid option selected.")
        continue
    else: break

# Open and Sellect File
file_path = input("Enter the file path: ")
if option == "0":
    subprocess.run(["cls"], shell=True)
    subprocess.run(["git", "status"], cwd=file_path)
    proceed = input("Do you want tp proceed? (y/n): ")
    if proceed.lower() == "y":
        while True:
            option = input("1. for push\n2. for add, auto commit & push\n3. for add and commit chosed command\n"
                "4. add changes to previous commit\nfirst for the first time pushing\nexit for exit\nEnter Your Choice: ")
            if option == "exit":
                sys.exit()
            if option != "1" and option != "2" and option != "3" and option != "4" and option != "first":
                print("Invalid option selected.")
                continue
            else: break
            
          
if option == "1":
    subprocess.run(["git", "push"], cwd=file_path)

elif option == "2":
    # get the current date and time
    current_time = datetime.datetime.now().astimezone(tzlocal.get_localzone())
    timezone = current_time.strftime("%Z" + "%z") [:-2]
    time_commit = current_time.strftime("%m-%d-%Y" " at "+"%H:%M:%S") + " (" + timezone + ")"

    #add and commit changes
    subprocess.run(["git", "add", "."], cwd=file_path)
    subprocess.run(["git", "commit", "-m", time_commit], cwd=file_path)

    pushdecision = input("Do you want to push the changes? (y/n): ")
    if pushdecision.lower() == "y": 
        subprocess.run(["git", "push"], cwd=file_path)

elif option == "3":
    subprocess.run(["git", "add", "."], cwd=file_path)
    commit_message = input("Enter a commit message: ")
    subprocess.run(["git", "commit", "-m", commit_message], cwd=file_path)

elif option == "4":
    subprocess.run(["git", "add", "."])
    confirm_new_commit_message = input("Do you want new commit message (y or n): ")
    if confirm_new_commit_message.lower() == "y":
        new_commit_message = input("Enter a new commit message: ")
        subprocess.run(["git", "commit", "--amend", "-m", new_commit_message], cwd=file_path)
    else:
        subprocess.run(["git", "commit", "--amend", "--no-edit"], cwd=file_path)
elif option == "first":
    subprocess.run(["git", "push", "--set-upstream", "origin", "main" ], cwd=file_path)
else:
    print("How did we get here?") 

