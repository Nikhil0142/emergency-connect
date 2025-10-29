import qrcode

# URL of your local Flask app
url = "http://127.0.0.1:5000/"

# Generate QR code
qr = qrcode.make(url)

# Save the QR image
qr.save("emergency_service_qr.png")

print("✅ QR code generated successfully! File saved as 'emergency_service_qr.png'")
print("Scan it to open your local Flask app.")
