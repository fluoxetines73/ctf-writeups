import hashlib

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

from cryptolib.ecc.curve import ECCurve, Point


def is_pkcs7_padded(message):
    padding = message[-message[-1]:]
    return all(padding[i] == len(padding) for i in range(0, len(padding)))


def decrypt_flag(shared_secret: int, iv: str, ciphertext: str):
    # Derive AES key from shared secret
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    # Decrypt flag
    ciphertext = bytes.fromhex(ciphertext)
    iv = bytes.fromhex(iv)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = cipher.decrypt(ciphertext)

    if is_pkcs7_padded(plaintext):
        return unpad(plaintext, 16).decode('ascii')
    else:
        return plaintext.decode('ascii')

curve = ECCurve(497, 1768, 9739)
x = 4726
y1, y2 = curve.calYfromX(4726)
Q1 = Point(x, y1, curve)
Q2 = Point(x, y2, curve)
print(f"Q1: {Q1}")
print(f"Q2: {Q2}")
n_B = 6534
ss1 = n_B * Q1
ss2 = n_B * Q2
print(ss1)
print(ss2)


shared_secret = ss1.getX()
print(f"share secret: {shared_secret}")
iv = "cd9da9f1c60925922377ea952afc212c"
ciphertext = "febcbe3a3414a730b125931dccf912d2239f3e969c4334d95ed0ec86f6449ad8"

print(decrypt_flag(shared_secret, iv, ciphertext))
