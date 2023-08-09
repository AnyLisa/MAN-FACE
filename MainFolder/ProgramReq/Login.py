import time
import shutil
import sys
import os
import socket
import sys
import colorama
import subprocess
from colorama import Fore
colorama.init()
from getpass import getpass
from urllib.request import urlopen

def Key(users):
    while True:
        username = input("Username: ")
        password = getpass("Password: ")

        for u in users:
            if username == u[0]:
                if password == u[1]:
                    print(f"{Fore.GREEN}Success{Fore.WHITE}")
                    time.sleep(1)
                    DeskTopUsername = os.getlogin()
                    print("Desktop user's username:", DeskTopUsername)
                    def run_MainPython_file(file_path):
                        try:
                            subprocess.run(["python", file_path], check=True)
                        except FileNotFoundError:
                            print("Main file was not found. Wanna install it? If no then it will exit.")
                            ManFace_Install = input("Y/N: ")
                            if ManFace_Install == "Y":
                                print(f"{Fore.GREEN}Installing...{Fore.WHITE}")
                                time.sleep(2.5)
                                sys.exit()
                            if ManFace_Install == "y":
                                print(f"{Fore.GREEN}Installing...{Fore.WHITE}")
                                time.sleep(2.5)
                                sys.exit()
                            if ManFace_Install == "N":
                                print("You have to install ManFace for it to work. Exiting...")
                                time.sleep(2.5)
                                sys.exit()
                            if ManFace_Install == "n":
                                print("You have to install ManFace for it to work. Exiting...")
                                time.sleep(2.5)
                                sys.exit()

                    script_directory = os.path.dirname(os.path.abspath(__file__))
                    """print("Script directory:", script_directory)"""

                    appdata_dir_ = open("dwadwa.txt", "w+")
                    appdata_dir_.write(script_directory)
                    appdata_dir_.close()

                    source_path = "/MainFolder/"
                    destination_path = script_directory
                    def checkUserFile():
                        usernamePrint = open("User.txt", "w+")
                        usernamePrint.write(username)
                        usernamePrint.close()

                    def checkUserFileDir():
                        UserLocation = "/MainFolder/User.txt"
                        UserDestination = script_directory
                        if "User.txt" in "/MainFolder/ProgramReq/":
                            print(f"{Fore.GREEN}User.txt file found{Fore.WHITE}")
                            time.sleep(1)
                        elif not "User.txt" in "/MainFolder/ProgramReq/":
                            print(f"File {Fore.RED}not{Fore.WHITE} found, attempting to move it do not close this window...")
                            if "User.txt" in "/MainFolder/":
                                shutil.move(UserLocation, UserDestination)
                        elif not "User.txt" in "/MainFolder/User.txt":
                            print(f"No User.txt file found, creating one now, do {Fore.RED}not{Fore.WHITE} close this window...")
                            checkUserFile()
                            time.sleep(1)
                            shutil.move(UserLocation, UserDestination)

                    def check_item_in_directory(path, item_name):
                        item_path = os.path.join(path, item_name)
                        if os.path.exists(item_path):
                            if os.path.isfile(item_path):
                                print(f"{item_name} is a file and exists in {directory_path}.")
                                time.sleep(5)
                            elif os.path.isdir(item_path):
                                print(f"{item_name} is a folder and exists in {directory_path}.")
                                time.sleep(5)
                        else:
                            print(f"{item_name} does not exist in the directory.")

                    directory_path = script_directory
                    item_name = "User.txt"

                    if item_name in directory_path:
                        print("User.txt is already in", directory_path)
                    if not item_name in directory_path:
                        checkUserFile()
                        time.sleep(2.5)
                        check_item_in_directory(directory_path, item_name)
                        time.sleep(2.5)
                        shutil.move(item_name, destination_path)
                    else:
                        print(item_name, "was not found anywhere")

                    """
                    if "User.txt" in "/MainFolder/ProgramReq/":
                        print(f"{Fore.GREEN}User.txt file found{Fore.WHITE}")
                        time.sleep(1)
                    elif not "User.txt" in "/MainFolder/ProgramReq/":
                        print(f"File {Fore.RED}not{Fore.WHITE} found, attempting to move it do not close this window...")
                        if "User.txt" in "/MainFolder/":
                            shutil.move(source_path, destination_path)
                        elif not "User.txt" in "/MainFolder/User.txt":
                            print(f"No User.txt file found, creating one now, do {Fore.RED}not{Fore.WHITE} close this window...")
                            checkUserFile()
                            time.sleep(1)
                            shutil.move(source_path, destination_path)
                    time.sleep(3)
                    if not is_admin():
                        file_path = "/MainFolder/ProgramReq/MANFACEv1.0.0.py"
                        run_MainPython_file(file_path)
                    elif is_admin():
                        file_path = "/MainFolder/ProgramReq/MANFACEv1.0.0.py"
                        run_MainPython_file(file_path)
                    time.sleep(2.5)
                    """
                    return username
        print(f"Username or password is {Fore.RED}incorrect{Fore.WHITE}")

users = [["nils", "nils2022"], ["bad", "water2022"]]

def is_admin():
    try:
        # Attempt to write a test file to the system directory
        with open(os.path.join(os.environ["SystemRoot"], "test.txt"), "w") as test_file:
            test_file.write("This is a test")
        # If the file was written successfully, delete it and return True (admin privileges)
        os.remove(os.path.join(os.environ["SystemRoot"], "test.txt"))
        return True
    except:
        # If an exception occurs, return False (not admin privileges)
        return False

def keystart():
    if not is_admin():
        os.system(f"cls && title Login - MAN-FACE v1.0.0 WARNING: You are running ManFace without admin privileges, some options might fail and crash.")
    elif is_admin():
        os.system(f"cls && title Login - MAN-FACE v1.0.0 RUNNING AS ADMIN")
    Key(users) # this add the menu "gui"

def check_internet_connection():
    try:
        # Try to create a socket for a specific address and port (www.google.com, 80)
        # You can change the address and port to any well-known server on the internet.
        # We're just using Google's server as an example.
        host = "www.google.com"
        port = 80
        timeout = 1  # Timeout in seconds

        # Create a socket object
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        # Try to connect to the server
        sock.connect((host, port))

        # If the connection is successful, print the status
        print(f"{Fore.GREEN}SUCCESSFULLY CONNECTED TO SERVER{Fore.WHITE}")

        # Close the socket
        sock.close()
        time.sleep(1)
        keystart()
    except Exception as e:
        # If there's an exception, assume no internet connection
        print(f"{Fore.RED}FAILED TO CONNECT TO SERVER{Fore.WHITE}")
        print(f"{Fore.WHITE}REASSON: {e}{Fore.WHITE}")
        time.sleep(1)
        print(f"{Fore.GREEN}RETRYING...{Fore.WHITE}")
        check_internet_connection()

def FirstStart():
    if __name__ == "__main__":
        print("CHECKING IF ADMIN...")
    if not is_admin():
        print(f"{Fore.RED}WARNING:{Fore.WHITE} You are running ManFace without admin privileges, some options might fail and crash.")
        time.sleep(2.5)
        print("IF IT FAILES TO CONNECT THEN RUN IT AGAIN AND IT SHOULD WORK")
        time.sleep(1)
        if __name__ == "__main__":
            check_internet_connection()
    if is_admin():
        print(f"{Fore.GREEN}RUNNING AS ADMIN{Fore.WHITE}")
        time.sleep(2)
        print("IF IT FAILES TO CONNECT THEN RUN IT AGAIN AND IT SHOULD WORK")
        time.sleep(1)
        if __name__ == "__main__":
            check_internet_connection()

def startFirstStart():
    if not is_admin():
        os.system(f"cls && title Connecting - MAN-FACE v1.0.0 WARNING: You are running ManFace without admin privileges, some options might fail and crash.")
    if is_admin():
        os.system(f"cls && title Connecting - MAN-FACE v1.0.0 RUNNING AS ADMIN")
    FirstStart()
startFirstStart()
