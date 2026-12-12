# Curves and Logs

- **Source:** [CryptoHack, Elliptic Curves](https://cryptohack.org/challenges/ecc/)
- **Category:** crypto

## What we are given

The curve `y^2 = x^3 + 497x + 1768 (mod 9739)`, Alice's public point `Q_A` and Bob's secret integer `n_B`.

## Solution

This is plain elliptic curve Diffie-Hellman, with nothing to break. Alice and Bob reach the same point because

```
n_B * Q_A = n_B * (n_A * G) = n_A * (n_B * G) = n_A * Q_B
```

We hold `n_B`, so `solve.py` computes `S = n_B * Q_A` and hashes the x coordinate of `S` with SHA-1.

## Takeaway

The scheme is only as strong as the discrete logarithm. With a 14-bit prime, finding `n_B` from `Q_B` by brute force would also be easy.
