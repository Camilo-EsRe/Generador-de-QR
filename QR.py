import qrcode

qr = qrcode.QRCode(version=1,
                
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=7,
                    border=2)

qr.add_data('https://youtu.be/iO9bUjlg3Rg?list=RDiO9bUjlg3Rg')
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save('C:/Users/cestr/Desktop/PORTAFOLIO PYTHON/qrparamimujer.png')                 