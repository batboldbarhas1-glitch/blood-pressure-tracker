import csv
from datetime import datetime
import os

FILE = "blood_pressure.csv"

def save_reading():
    print("\n--- Blood Pressure Tracker ---")

    systolic = input("Systolic (дээд): ")
    diastolic = input("Diastolic (доод): ")
    pulse = input("Pulse (зүрхний цохилт): ")

    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "Date", "Systolic",
                "Diastolic", "Pulse"
            ])

        writer.writerow([
            date, systolic, diastolic, pulse
        ])

    print("Амжилттай хадгаллаа!")

def show_readings():
    if not os.path.exists(FILE):
        print("Бүртгэл байхгүй байна.")
        return

    with open(FILE, "r") as f:
        for row in csv.reader(f):
            print(row)

while True:
    print("\n1. Бүртгэх")
    print("2. Түүх харах")
    print("3. Гарах")

    choice = input("Сонголт: ")

    if choice == "1":
        save_reading()
    elif choice == "2":
        show_readings()
    elif choice == "3":
        break
    else:
        print("Буруу сонголт!")