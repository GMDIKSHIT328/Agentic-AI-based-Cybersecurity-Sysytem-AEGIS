import time
import requests

TARGET = "http://127.0.0.1:8000/run"

def normal_traffic():
    for _ in range(10):
        requests.get(TARGET, timeout=3)
        print("Normal demo event sent")
        time.sleep(1)

def burst_traffic():
    for _ in range(50):
        requests.get(TARGET, timeout=3)
        print("Burst demo event sent")

if __name__ == "__main__":
    print("AEGIS Safe Traffic Demo")
    print("1. Normal traffic")
    print("2. Burst traffic")
    choice = input("Select: ").strip()

    if choice == "1":
        normal_traffic()
    elif choice == "2":
        burst_traffic()
    else:
        print("Invalid choice.")
