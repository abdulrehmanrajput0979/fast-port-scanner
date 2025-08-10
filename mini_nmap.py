#!/usr/bin/env python3
"""
mini_nmap.py - Simple Nmap-like TCP connect port scanner with basic banner grab.
Usage: python3 mini_nmap.py <target> [start_port] [end_port] [threads]
Example: python3 mini_nmap.py 127.0.0.1 20 1024 200
* Only use against targets you own or have permission to scan.
"""

import socket, sys, threading, queue, time

def scan_port(target, port, timeout=1.0):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((target, port))
        try:
            s.sendall(b'HEAD / HTTP/1.0\r\n\r\n')
        except Exception:
            pass
        try:
            data = s.recv(1024)
            banner = data.decode(errors='ignore').strip().splitlines()[0] if data else ''
        except Exception:
            banner = ''
        s.close()
        return True, banner
    except Exception:
        return False, ''

def worker(target, q, results):
    while True:
        try:
            port = q.get_nowait()
        except Exception:
            return
        open_, banner = scan_port(target, port, timeout=1.0)
        if open_:
            results.append((port, banner))
        q.task_done()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 mini_nmap.py <target> [start_port] [end_port] [threads]")
        sys.exit(1)
    target = sys.argv[1]
    start_port = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end_port = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
    threads = int(sys.argv[4]) if len(sys.argv) > 4 else 100

    ports = range(start_port, end_port + 1)
    q = queue.Queue()
    for p in ports:
        q.put(p)
    results = []
    workers = []
    start = time.time()
    for _ in range(min(threads, len(ports))):
        t = threading.Thread(target=worker, args=(target, q, results))
        t.daemon = True
        t.start()
        workers.append(t)
    q.join()
    duration = time.time() - start
    results.sort()
    print(f"mini_nmap scan report for {target}")
    print(f"Scanned ports {start_port}-{end_port} in {duration:.2f}s\n")
    if results:
        print("PORT     STATE    SERVICE/BANNER")
        for port, banner in results:
            svc = banner if banner else "open"
            print(f"{port:<8} open     {svc}")
    else:
        print("No open TCP ports found in the scanned range.")

if __name__ == '__main__':
    main()
