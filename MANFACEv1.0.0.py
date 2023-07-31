import time
import threading
import rsa
import os
import socket
import sys
import colorama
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

    [0]Exit         [5]
    [1]DDoS         [6]Chat
    [2]             [7]
    [3]Port-Checker [8]Logout
    [4]Ip-Grabber   [9]Refresh
    """ #use this website "https://patorjk.com/software/taag/#p=display&f=Big&t=Type%20Something%20" and paste it at the first 3

    for char in welcome:
       print(char, end = '', flush = True)
       time.sleep(0.0005) #here is how you change the time it takes to write out the text.

    for char in text:
       print(char, end = '', flush = True)
       time.sleep(0.000001) #here is how you change the time it takes to write out the text.
    PGM = True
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
        os.system("cls && title DDoS - MAN-FACE v1.0.0")
        check_ports(command, ports)

    if command == "0":
        time.sleep(0.5)
        print("    Bye, love")
        time.sleep(2)
        sys.exit(0)

    if command == "1":
        time.sleep(0.5)
        DDoS()

    if command == "2":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    if command == "3":
        command = input("    IP Adress: ")
        ports = [21, 22, 53, 80, 443, 8080]
        check_portsStart()
        time.sleep(1)
        exit_command()

    if command == "4":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    if command == "5":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    if command == "6":
        time.sleep(0.5)
        chat()

    if command == "7":
        print("    Doesn't work")
        time.sleep(1)
        onstart()

    if command == "8":
        time.sleep(0.5)
        print("    Get pranked")
        time.sleep(1)
        onstart()

    if command == "9":
        time.sleep(0.5)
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

    if command == "N":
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

    for char in command:
        print(char, end = '', flush = True)
        time.sleep(0.01)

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

def Key(users):
    while True:
        username = input("Username: ")
        password = getpass("Password: ")

        for u in users:
            if username == u[0]:
                if password == u[1]:
                    print(f"{Fore.GREEN}Success{Fore.WHITE}")
                    
                    time.sleep(1)
                    onstart()
                    return username
        print(f"Username or password is {Fore.RED}incorrect{Fore.WHITE}")

users = [["nils", "nils2022"], ["bad", "water2022"]]

def keystart():
    os.system("cls && title Key - MAN-FACE v1.0.0")# this will clear the commands written and all the prints after the command has executed
    Key(users) # this add the menu "gui"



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

if __name__ == "__main__":
    print("CHECKING IF ADMIN...")
    if is_admin():
        print("DONE")
        time.sleep(2)
        print("IF IT FAILES TO CONNECT THEN RUN IT AGAIN AND IT SHOULD WORK")
        time.sleep(1)
        if __name__ == "__main__":
            check_internet_connection()

    else:
        print("RUN AS ADMIN")
        time.sleep(2)
        sys.exit()
        # You may prompt the user to rerun the script with admin rights if needed.
        # However, this might not be applicable or desired in all scenarios.
