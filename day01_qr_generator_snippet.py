"""
DAY 01 — Python QR Code Generator
By Banker Who Codes
YouTube:   https://youtube.com/@bankerwhocodes
Instagram: https://instagram.com/bankerwhocodes_

Setup (run once in terminal):
    pip install "qrcode[pil]"

Run:
    python day01_qr_generator_snippet.py
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_H

# 1. Configure the QR engine (Level H recovers up to 30% damage/glare)
qr = qrcode.QRCode(
    error_correction=ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

# 2. Replace with your own website, portfolio, or link
qr.add_data("https://youtube.com/@bankerwhocodes")

# Bonus: Want a Guest Wi-Fi QR instead? Uncomment below and replace with your details:
# qr.add_data("WIFI:T:WPA;S:YourWiFiName;P:YourPassword;;")

# 3. Build the matrix & style colors
img = qr.make_image(fill_color="#0F172A", back_color="#FFFFFF")

# 4. Save ready-to-scan PNG in the same folder
img.save("qr_code.png")
print("Saved qr_code.png successfully!")
