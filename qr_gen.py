import qrcode  # Import the qrcode library

# Create a QR code with the text "Follow @Pycode.Hubb!"
qr = qrcode.make("https://github.com/raveendra8523")

# Save the generated QR code as an image file
qr.save("ravi.jpg")

# Print a confirmation message
print("QR Code generated and saved as 'ravi.jpg'!")