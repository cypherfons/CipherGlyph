"""Güçlü bir şifre üretir ve QR koda çevirir.
Kullanım: python sifre_qr.py [uzunluk]
"""
import secrets, string, sys
import qrcode

SEMBOLLER = "!@#$%&*?-_"
GRUPLAR = [string.ascii_lowercase, string.ascii_uppercase, string.digits, SEMBOLLER]

def sifre_uret(uzunluk=16):
    while True:  # her gruptan en az bir karakter olsun
        s = "".join(secrets.choice("".join(GRUPLAR)) for _ in range(uzunluk))
        if all(any(c in grup for c in s) for grup in GRUPLAR):
            return s

def main():
    try:
        uzunluk = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    except ValueError:
        sys.exit("Uzunluk bir sayı olmalı.")
    if not 8 <= uzunluk <= 128:
        sys.exit("Uzunluk 8 ile 128 arasında olmalı.")
    sifre = sifre_uret(uzunluk)
    qr = qrcode.QRCode(border=4)
    qr.add_data(sifre)
    qr.make(fit=True)
    print("Şifren:", sifre)
    qr.print_ascii(invert=True)   # terminalde ASCII QR
    qr.make_image(fill_color="#1a1033", back_color="white").save("sifre_qr.png")
    print("QR kaydedildi: sifre_qr.png")

if __name__ == "__main__":
    main()
