import hashlib

from cryptolib.ecc.curve import ECCurve, Point

# The Elliptic Curve Diffie-Hellman Key Exchange goes as follows:
curve = ECCurve(497, 1768, 9739)

G = Point(1804, 5368, curve)
Q_A = Point(815, 3190, curve)
n_B = 1829

S = n_B * Q_A
x = str(S.getX()).encode()

h = hashlib.sha1(x).hexdigest()
print(h)