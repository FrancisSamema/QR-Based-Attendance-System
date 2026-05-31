# 🎯 Smart QR-Based Attendance System

A Python-based Smart QR Attendance Management System that automates attendance tracking using QR Codes and webcam scanning.

## 📌 Features

- ✅ QR Code Generation for Students
- ✅ Real-Time QR Code Scanning
- ✅ Automatic Attendance Recording
- ✅ Attendance Status Classification
  - Present
  - Half Day
  - Late
  - Absent
- ✅ Staff Login Authentication
- ✅ Password Recovery System
- ✅ Attendance Dashboard
- ✅ Search & Filter Attendance Records
- ✅ Daily and Monthly Attendance Charts
- ✅ Excel Report Generation
- ✅ Offline Functionality

---

## 🛠 Technologies Used

- Python 3
- Tkinter / CustomTkinter
- OpenCV
- QRCode Library
- Pandas
- OpenPyXL
- HTML
- CSS
- JavaScript
- Chart.js

---

## 📂 Project Structure

```text
Smart-QR-Attendance-System/
│
├── main_ultra.py                # Main Application
├── scanner.py                   # QR Scanner Module
├── generate_qr.py               # QR Generator
├── generate_report.py           # Dashboard & Excel Generator
│
├── students.csv                 # Student Database
├── attendance.csv               # Attendance Records
├── attendance.xlsx              # Generated Excel Report
│
├── attendance_dashboard.html    # Dashboard
├── gradient_bg.png              # Background Image
├── user.json                    # Login Credentials
│
└── QR_Codes/                    # Generated QR Codes