import time
import threading
import rsa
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


def menu2():
    global onstart2

    time.sleep(1)
    with open("User.txt", "rb") as file:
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

    [11]             [16]
    [12]             [17]
    [13]             [18]
    [14]             [19]
    [15]             [20]Next Page(3)
    """ #use this website "https://patorjk.com/software/taag/#p=display&f=Big&t=Type%20Something%20" and paste it at the first 3

    for char in welcome:
       print(char, end = '', flush = True)
       time.sleep(0.0005) #here is how you change the time it takes to write out the text.

    for char in text:
       print(char, end = '', flush = True)
       time.sleep(0.000001) #here is how you change the time it takes to write out the text.

