import shutil
import time
import sys

source_path = "User.txt"
destination_path = "ProgramReq"

if "User.txt":
    shutil.move(source_path, destination_path)

if not "User.txt":
    print("File not found")
    time.sleep(2.5)
    sys.exit()
