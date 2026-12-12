# ctf-writeups

Writeups for the CTF and cryptography challenges I have solved.

- `platforms/`: permanent platforms such as CryptoHack
- `events/<year>/<event>/`: competitions, added only after they end
- `_template/`: copy this to start a new writeup

Each challenge has its own directory with a `README.md` explaining the idea and a `solve.py`.
Flags are left out. Elliptic curve code comes from my
[crypto-from-scratch](https://github.com/fluoxetines73/crypto-from-scratch) library.

```bash
uv sync
uv run python platforms/cryptohack/elliptic-curves/curves-and-logs/solve.py
```
