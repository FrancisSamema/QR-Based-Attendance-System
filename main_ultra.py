import tkinter as tk
import customtkinter as ctk
import subprocess
from PIL import Image, ImageTk
import csv
import os
import json

# ---------- FILE SETUP ----------
file = "attendance.csv"
USER_FILE = "user.json"

if not os.path.exists(file):
    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name","Reg No","Date","Time","Status"])

# ---------- USER FUNCTIONS ----------
def load_user():
    if not os.path.exists(USER_FILE):
        return None
    with open(USER_FILE, "r") as f:
        return json.load(f)

def save_user(username, password, security):
    with open(USER_FILE, "w") as f:
        json.dump({
            "username": username,
            "password": password,
            "security": security.lower()
        }, f)

# ---------- CUSTOM POPUPS ----------
def show_success(msg):
    popup = ctk.CTkToplevel(app)
    popup.geometry("300x180")
    popup.title("Success")
    popup.grab_set()

    ctk.CTkLabel(popup, text="✔ Success", font=("Arial", 20, "bold")).pack(pady=10)
    ctk.CTkLabel(popup, text=msg).pack(pady=5)

    ctk.CTkButton(popup, text="OK", command=popup.destroy).pack(pady=15)

def show_error(msg):
    popup = ctk.CTkToplevel(app)
    popup.geometry("300x180")
    popup.title("Error")
    popup.grab_set()

    ctk.CTkLabel(popup, text="❌ Error", font=("Arial", 20, "bold")).pack(pady=10)
    ctk.CTkLabel(popup, text=msg).pack(pady=5)

    ctk.CTkButton(popup, text="OK", command=popup.destroy).pack(pady=15)

# ---------- APP ----------
app = ctk.CTk()
app.title("QR Attendance System")
app.geometry("1000x600")

# Background
bg_image = Image.open("gradient_bg.png")
bg_image = bg_image.resize((1000,600))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(app, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Title
title = tk.Label(app,
                 text="QR Attendance System",
                 font=("Arial", 32, "bold"),
                 bg="#000000",
                 fg="white")
title.place(relx=0.5, rely=0.15, anchor="center")

# ---------- FUNCTIONS ----------
def generate_qr():
    subprocess.Popen(["python", "generate_qr.py"])
    show_success("QR Codes Generated Successfully")

def start_scan():
    show_success("Scanner Started")
    subprocess.Popen(["python", "scanner.py"])

def open_dashboard():

    user_data = load_user()

    login = ctk.CTkToplevel(app)
    login.title("Staff Login")
    login.geometry("350x400")

    ctk.CTkLabel(login, text="Staff Login", font=("Poppins", 24, "bold")).pack(pady=20)

    user = ctk.CTkEntry(login, placeholder_text="Username")
    user.pack(pady=10)

    pwd = ctk.CTkEntry(login, placeholder_text="Password", show="*")
    pwd.pack(pady=10)

    # ---------- FIRST TIME ----------
    if user_data is None:

        sec = ctk.CTkEntry(login, placeholder_text="Security Answer")
        sec.pack(pady=10)

        def create_account():
            if user.get() and pwd.get() and sec.get():
                save_user(user.get(), pwd.get(), sec.get())
                show_success("Account Created Successfully")
                login.destroy()
            else:
                show_error("Fill all fields")

        ctk.CTkButton(login, text="Create Account", command=create_account).pack(pady=15)

    else:

        # ---------- LOGIN ----------
        def check():
            if user.get() == user_data["username"] and pwd.get() == user_data["password"]:

                subprocess.run(["python", "generate_report.py"])
                path = os.path.realpath("attendance_dashboard.html")
                os.startfile(path)

                login.destroy()
            else:
                show_error("Invalid Login")

        ctk.CTkButton(login, text="Login", command=check).pack(pady=10)

        # ---------- FORGOT PASSWORD ----------
        def forgot_password():

            change_win = ctk.CTkToplevel(login)
            change_win.geometry("300x300")
            change_win.title("Reset Password")

            answer = ctk.CTkEntry(change_win, placeholder_text="Security Answer")
            answer.pack(pady=10)

            new_pwd = ctk.CTkEntry(change_win, placeholder_text="New Password", show="*")
            new_pwd.pack(pady=10)

            def update():
                if answer.get().lower() == user_data["security"]:
                    save_user(user_data["username"], new_pwd.get(), user_data["security"])
                    show_success("Password Reset Successful")
                    change_win.destroy()
                else:
                    show_error("Wrong Answer")

            ctk.CTkButton(change_win, text="Reset Password", command=update).pack(pady=10)

        ctk.CTkButton(login, text="Forgot Password?", command=forgot_password).pack(pady=5)

# ---------- BUTTONS ----------
btn1 = tk.Button(app,
                 text="Generate QR Codes",
                 font=("Arial", 14),
                 width=20,
                 height=2,
                 bg="#2E6F9E",
                 fg="white",
                 command=generate_qr)

btn1.place(relx=0.5, rely=0.40, anchor="center")

btn2 = tk.Button(app,
                 text="Start Scanning",
                 font=("Arial", 14),
                 width=20,
                 height=2,
                 bg="#1F4E79",
                 fg="white",
                 command=start_scan)

btn2.place(relx=0.5, rely=0.52, anchor="center")

btn3 = tk.Button(app,
                 text="Attendance Dashboard",
                 font=("Arial", 14),
                 width=20,
                 height=2,
                 bg="#2FA36B",
                 fg="white",
                 command=open_dashboard)

btn3.place(relx=0.5, rely=0.64, anchor="center")

app.mainloop()    #pink secret code or letter 