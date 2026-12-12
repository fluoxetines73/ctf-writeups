from cryptolib.ecc.curve import ECCurve, Point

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

import hashlib

ss = str(ss1.getX()).encode()

h = hashlib.sha1(ss).hexdigest()
print(h)