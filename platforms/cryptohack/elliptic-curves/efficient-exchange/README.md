# Efficient Exchange

- **Source:** [CryptoHack, Elliptic Curves](https://cryptohack.org/challenges/ecc/)
- **Category:** crypto

## What we are given

The curve `y^2 = x^3 + 497x + 1768 (mod 9739)`, only the x coordinate of Alice's public point, Bob's secret `n_B`, and a ciphertext encrypted with AES-CBC under a key derived from the shared secret.

## Solution

1. **Recover y.** Compute `y^2 = x^3 + 497x + 1768`. Since `9739 = 3 (mod 4)`, a square root is `(y^2)^((p+1)/4) mod p`.
2. **Choose a sign.** The roots `y` and `-y` give the points `Q` and `-Q`. It does not matter which one we take: `n_B * (-Q) = -(n_B * Q)`, and a point and its negative have the same x coordinate.
3. **Decrypt.** The AES key is the first 16 bytes of the SHA-1 hash of the shared x coordinate.

`findY.py` shows both candidate points leading to the same x. `solve.py` does the full decryption.

## Takeaway

Sending y is redundant when only x is used for the shared secret. Real protocols send x plus one sign bit (compressed points), or x alone as in X25519.
