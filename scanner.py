import cv2
import csv
from datetime import datetime
import os
import subprocess

# ---------- STATUS LOGIC ----------
def get_status(now):
    total = now.hour*60 + now.minute  #time

    if total <= (9*60 + 15):
        return "Present"
    elif total <= (12*60 + 30):
        return "Half Day"
    elif total <= (16*60):
        return "Late"
    else:
        return "Absent"


def start_scanner():

    students = {}

    # ---------- LOAD STUDENTS ----------
    with open("students.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            students[row["reg_no"].strip()] = row["name"].strip()

    today = datetime.now().strftime("%d-%m-%Y")

    marked_today = set()

    # ---------- LOAD ALREADY MARKED ----------
    if os.path.exists("attendance.csv"):
        with open("attendance.csv") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["Date"].strip() == today:
                    marked_today.add(row["Reg No"].strip())

    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    with open("attendance.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow(["Name","Reg No","Date","Time","Status"])

        while True:

            ret, frame = cap.read()
            if not ret:
                break

            data, bbox, _ = detector.detectAndDecode(frame)

            if data:

                reg = data.strip()

                if reg in students:

                    if reg in marked_today:
                        print("⚠ Already marked today")
                        break

                    now = datetime.now()
                    time_now = now.strftime("%H:%M:%S")

                    status = get_status(now)

                    writer.writerow([
                        students[reg],
                        reg,
                        today,
                        time_now,
                        status
                    ])

                    print(f"✅ {students[reg]} → {status}")

                    marked_today.add(reg)

                    subprocess.run(["python", "generate_report.py"])
                    break

                else:
                    print("❌ Unknown QR")

            cv2.imshow("Scanner", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_scanner()