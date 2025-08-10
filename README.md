# mini_nmap - Simple Python TCP Port Scanner

This is a small educational project that demonstrates a TCP "connect" port scanner (like a tiny subset of nmap).
It is intended for learning and defensive testing **only**. Do **not** use it to scan networks or systems you don't own or have explicit permission to test.

Files included:
- `mini_nmap.py` - the scanner script (Python 3).
- `README.md` - this file.
- `LICENSE.txt` - simple permissive note.

Usage example (locally):
```bash
python3 mini_nmap.py 127.0.0.1 1 1024 200
```

This environment runs the script against `127.0.0.1` and saves a screenshot of the output.