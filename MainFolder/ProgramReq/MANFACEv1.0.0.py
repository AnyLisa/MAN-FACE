import time
import threading
import rsa
import shutil
import os
import socket
import sys
import colorama
import zipfile
import subprocess
from colorama import Fore
colorama.init()
from getpass import getpass
from urllib.request import urlopen



PGM = False
S_CONNECTED = False

port21 = False
port22 = False
port53 = False
port80 = False
port443 = False
port8080 = False

def menu():
    global onstart
    time.sleep(1)
    source_path = "/MainFolder/"
    script_directory = os.path.dirname(os.path.abspath(__file__))
    """print("Script directory:", script_directory)"""
    def checkUserFile():
        usernamePrint = open("User.txt", "w+")
        usernamePrint.write(line2.decode())
        usernamePrint.close()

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
    elif not item_name in directory_path:
        checkUserFile()
        time.sleep(2.5)
        check_item_in_directory(directory_path, item_name)
        time.sleep(2.5)
        shutil.move(item_name, directory_path)
    else:
        print(item_name, "was not found anywhere")
    
    with open(item_name, "r") as file:
        for line2 in file:
            line2 = line2.strip()

    welcome = """
  Welcome To"""

    text = f"""
    {Fore.RED}                                                                   
                 ...                                                            ...
              !G&&&&&B5~                                                    ~YB&&&&#P!
              ..:!G&@@@@&Y.             .:~!77!~~~~~~!77!~:.             .J&@@@@&P!:..
                   .5&@&&@&Y.       .~YGG5?!:.         :~?5GGY!.        J&@&&&&5.
                     ^&@&&&@&!    !P#B5?~:.....      .. ..:^!5B#G7.   !&@&&&@&~
                      .#@&&&&@G^J&@&G7:   :^^.        .^^.   :!G&@&5:P@@&&&&&:
                          #@&&&@G ... 5:B&Y~..   ~? . .:~Y&#.5 ..: G@&&&&&
                          !@&&&&!     777@! .   .~~.   . ~@?~!     ~&&&&@?
                           !&@&&&&Y.   ?:#P. 7^^:..:^^7 .P&:J   .Y&&&&@&?
                         :!^.J@P^^G&5. .!!PY^^7~ :^ ~7~^JP!7. .P&B^~Y@5:^!:
                 ███╗   ███╗ █████╗ ███╗   ██╗        ███████╗ █████╗  ██████╗███████╗
                 ████╗ ████║██╔══██╗████╗  ██║        ██╔════╝██╔══██╗██╔════╝██╔════╝
                 ██╔████╔██║███████║██╔██╗ ██║ █████╗ █████╗  ███████║██║     █████╗  
                 ██║╚██╔╝██║██╔══██║██║╚██╗██║ ╚════╝ ██╔══╝  ██╔══██║██║     ██╔══╝  
                 ██║ ╚═╝ ██║██║  ██║██║ ╚████║        ██║     ██║  ██║╚██████╗███████╗
                 ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝        ╚═╝     ╚═╝  ╚═╝ ╚═════╝╚══════╝
                             :?PY7~^^~~^~!JG:!!@@&#@@7!:GY7~~~~^^~7YP?:
                               ^B&&&&&&#7:?Y:77##J7#&J7.?!^!B&&&&&&#^
                                 Y&#&&&@@~   ^7^ .. ^!^   :&@&&@#&5
                                  PYG&&&@J ^^^.  ..  .^~: ~@&&#B7G
                                  J7:#B@&PG5G~P~?  7~P~B5GP&@#B~~Y
                                  BY 7J&&5YGB55@!Y5!&P5BP55&@Y? 7#
                                  5&:~JGGBP!J.^P JY Y^.J^YBGGY~.BG
                                   ~PB~.^Y&&B5GYJ5P?P?5G&&Y7.^BG!
                                     .57 J?BPG&5?Y5?#5BPB?Y.!P:
                                       JG:^J!!7??Y5J7?!~Y^.P5
                                        5# .:~ 7 ?Y 7.~:. BG
                                        .#G!:. . PB ^ .:7P#.
                                          75BG5^ ~7 ^YP#P7
                                             ..~7~^7~..
                                                 .. 
    {Fore.WHITE}
    
    MADE BY SWEDISH MAN
    DISCORD: swedish.man
    VERSION: 1.0.0
    PAGE: 1
    USER: {line2.decode()}

    [0]Exit         [5]Zip-bruteforce
    [1]DDoS         [6]Chat
    [2]             [7]
    [3]Port-Checker [8]Logout
    [4]Ip-Grabber   [9]Next Page(2)
    """ #use this website "https://patorjk.com/software/taag/#p=display&f=Big&t=Type%20Something%20" and paste it at the first 3

    for char in welcome:
       print(char, end = '', flush = True)
       time.sleep(0.0005) #here is how you change the time it takes to write out the text.

    for char in text:
       print(char, end = '', flush = True)
       time.sleep(0.000001) #here is how you change the time it takes to write out the text.
    def check_ports(ip, ports):
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((ip, port))
            if result == 0:
                print(f"    Port {port} is {Fore.GREEN}open{Fore.WHITE}")
            else:
                print(f"    Port {port} is {Fore.RED}closed{Fore.WHITE}")
            sock.close()

    command = input("""
               \n    Enter a number: """)
    def check_portsStart():
        os.system("cls && title Port-Checker - MAN-FACE v1.0.0")
        check_ports(command, ports)

    if command == "0":
        time.sleep(0.5)
        print("    Bye, love")

        time.sleep(2)
        sys.exit(0)

    if command == "1":
        time.sleep(0.5)
        def run_ddos_file(file_path):
                try:
                    subprocess.Popen(["start", "cmd", "/k", "python", file_path], shell=True)
                except Exception as e:
                    print("    File not found. Do you have it installed?")
                    DDoSInstalled_ = input("    Y/N: ")
                    if DDoSInstalled_ == "Y":
                        print("    Check if the file is in the right dir.")
                        time.sleep(2)
                        onstart()
                    if DDoSInstalled_ == "y":
                        print("    Check if the file is in the right dir.")
                        time.sleep(2)
                        onstart()
                    if DDoSInstalled_ == "N":
                        print("    Do you wan't to install it?")
                        DDoS_Installed_ = input("   Y/N: ")
                        if DDoS_Installed_ == "Y":
                            print(f"{Fore.GREEN}    Installing...")
                    if DDoSInstalled_ == "n":
                        print("    Do you wan't to install it?")
                        if DDoS_Installed_ == "y":
                            print(f"{Fore.GREEN}    Installing...")
        if __name__ == "__main__":
            file_path = "DDoS/ManFace_DDoS.py"
            run_ddos_file(file_path)
        onstart()
    elif command == "2":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    elif command == "3":
        IPcommand = input("    IP Adress: ")
        if not IPcommand == "0.0.0.0":
            print(f"{Fore.RED}That is not an IP address.")
            time.sleep(2.5)
            check_portsStart()
        ports = [21, 22, 53, 80, 443, 8080]
        check_portsStart()
        time.sleep(1)
        exit_command()

    elif command == "4":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    elif command == "5":
        ZipFileName = input("    Enter the Zip-file name (with .zip): ")
        zip_file = zipfile.ZipFile(ZipFileName)

        if ZipFileName == "":
            print(f"{Fore.RED}  No file named like that found")
            time.sleep(2)
            onstart()

        if not "rockyou.txt":
            print("rockyou.txt is missing, do you wish to install it? Y/N: ")
            RockYou = input("")

        with open("rockyou.txt", "rb") as file:
            for line in file:
                line = line.strip()
                try:
                    zip_file.extractall(pwd=line)
                    print(f"{Fore.GREEN}    HIT ON: ", line.decode())
                    time.sleep(5)
                    onstart()
                except:
                    print(f"{Fore.RED}  NO HIT ON: ", line.decode())
                    continue
        time.sleep(1)
        onstart()

    elif command == "6":
        time.sleep(0.5)
        chat()

    elif command == "7":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    elif command == "8":
        time.sleep(0.5)
        print("    Get pranked")
        time.sleep(1)
        onstart()

    elif command == "9":
        time.sleep(0.5)
        import subprocess

        def run_python_file(file_path):
            try:
                subprocess.run(["python", file_path], check=True)
            except FileNotFoundError:
                print("    File not found. Do you have it installed?")
                PageInstalled_ = input("    Y/N: ")
                if PageInstalled_ == "Y":
                    print("    Check if the file is in the right dir.")
                    time.sleep(2)
                    onstart()
                if PageInstalled_ == "y":
                    print("    Check if the file is in the right dir.")
                    time.sleep(2)
                    onstart()
                if PageInstalled_ == "N":
                    print("    Do you wan't to install it?")
                    Page_Installed_ = input("   Y/N: ")
                    if Page_Installed_ == "Y":
                        print(f"{Fore.GREEN}    Installing...")
                if PageInstalled_ == "n":
                    print("    Do you wan't to install it?")
                    if Page_Installed_ == "y":
                        print(f"{Fore.GREEN}    Installing...")

        if __name__ == "__main__":
            file_path = "Pages/MANFACE_page2.py"  # Replace this with the actual path of the file you want to run
            run_python_file(file_path)
    else:
        print(f"    {Fore.RED}No such command...{Fore.WHITE}")
        time.sleep(2.5)
        onstart()

def exit_command():
    print("    Do you wanna exit?")
    command = input("    Y/N: ")
    
    if command == "Y":
        time.sleep(0.5)
        print("    Bye, love")
        time.sleep(1)
        sys.exit(0)
    elif command == "y":
            time.sleep(0.5)
            print("    Bye, love")
            time.sleep(1)
            sys.exit(0)
    elif command == "N":
        time.sleep(0.5)
        if PGM == True:
            for i in range(100):
                print("\n ")
        onstart()
    elif command == "n":
            time.sleep(0.5)
            if PGM == True:
                for i in range(100):
                    print("\n ")
            onstart()
    else:
        print(f"    {Fore.RED}No such command...{Fore.WHITE}")

def onstart():
    os.system("cls && title Home - MAN-FACE v1.0.0")# this will clear the commands written and all the prints after the command has executed
    menu() # this add the menu "gui"

def DDoS():
    print("\n    Run as admin for it to work. There's no botnets so for now it's a DoS")
    time.sleep(1)
    Target = input("\n    Enter target: ")
    time.sleep(0.5)

    for x in range(100):
        os.system(f"ping -t {Target}")
    print(x)
    onstart()

def DDoSstart():
    os.system("cls && title DDoS - MAN-FACE v1.0.0")
    DDoS()

def chat():
    def get_ipv4_address():
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

            s.connect(("8.8.8.8", 80))

            ipv4_address = s.getsockname()[0]

            s.close()

            return ipv4_address
        except Exception as e:
            print("Error occurred while fetching IPv4 address:", e)
            return None

    ipv4_address = get_ipv4_address()
    print("    Chat works but ending the session does not work yet. To end the session you have to restart")
    time.sleep(0.5)
    choice = input("\n    HOST (1) OR CONNECT (2): ")
    
    if choice == "1":
        print(f"{Fore.YELLOW}    HOSTING...{Fore.WHITE}")
        Chat_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        Chat_server.bind((ipv4_address, 9999))
        Chat_server.send(ipv4_address, Chat_client)
        Chat_server.listen()
        print(f"{Fore.GREEN}    HOSTING ON: {ipv4_address}:9999{Fore.WHITE}")
        

        Chat_client, _ = Chat_server.accept()
    elif choice == "2":
        print(f"{Fore.GREEN}    CONNECTING...{Fore.WHITE}")
        time.sleep(0.5)
        Chat_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        Chat_client.connect((ipv4_address, 9999))
        print(f"{Fore.GREEN}    CONNECTED TO: {Chat_server}{Fore.WHITE}")
    else:
        print(f"{Fore.RED}    FAILED TO CONNECT TO CHAT SERVER{Fore.WHITE}")
        time.sleep(3)
        onstart()

    def sending_message(c):
        while True:
            message = input("")
            c.send(message.encode())
            print(f"{Fore.GREEN}YOU:> {Fore.WHITE}" + message)

    def receiving_messages(c):
        while True:
            print(f"{Fore.GREEN}\nPARTNER:> {Fore.WHITE}" + c.recv(1024).decode())

    threading.Thread(target=sending_message, args=(Chat_client,)).start()
    threading.Thread(target=receiving_messages, args=(Chat_client,)).start()

def chatstart():
    os.system("cls && title Chat - MAN-FACE v1.0.0")
    chat()
onstart()