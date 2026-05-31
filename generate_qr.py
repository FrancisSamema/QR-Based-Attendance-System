import pandas as pd
import qrcode
import os

df = pd.read_csv("students.csv")

os.makedirs("QR_Codes", exist_ok=True)

for index, row in df.iterrows():
    qr_data = row['reg_no']
    img = qrcode.make(qr_data)
    img.save(f"QR_Codes/{row['reg_no']}.png")

print("✅ QR Codes Generated Successfully!")