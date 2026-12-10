
import urllib.request
import urllib.parse
import csv
import os
from datetime import datetime

ESP32_IP = "10.195.204.111"

LOG_FILE = "security_events.csv"


def save_log(message, status, response_text):

    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize(LOG_FILE) == 0:
            writer.writerow([
                "Timestamp",
                "Security Event",
                "Status",
                "ESP32 Response"
            ])

        writer.writerow([
            datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            message,
            status,
            response_text
        ])


def send_alert(message):

    encoded_message = urllib.parse.quote(message)

    url = f"http://{ESP32_IP}/alert?message={encoded_message}"

    try:
        response = urllib.request.urlopen(url, timeout=5)

        response_text = response.read().decode()

        print("Security Alert Sent!")
        print("ESP32 Response:", response_text)

        save_log(message, "SUCCESS", response_text)

    except Exception as error:

        print("Error:", error)

        save_log(message, "FAILED", str(error))


print("ESP32 DIGITAL FORENSIC SECURITY MONITOR")
print("----------------------------------------")

while True:

    print("\nChoose a security event:")
    print("1. Multiple Failed Login Attempts")
    print("2. Suspicious Network Activity")
    print("3. Unauthorized Access Attempt")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        send_alert("Multiple_Failed_Login_Attempts")

    elif choice == "2":
        send_alert("Suspicious_Network_Activity")

    elif choice == "3":
        send_alert("Unauthorized_Access_Attempt")

    elif choice == "4":
        print("Monitoring stopped.")
        break

    else:
        print("Invalid choice!")
