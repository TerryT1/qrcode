import qrcode

link = input("Enter the link: ").strip()
qr = qrcode.QRCode()
qr.add_data(link)
img = qr.make_image()
img.save("qrcode.png")