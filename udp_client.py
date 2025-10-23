#!/usr/bin/env python3
import socket, sys

SERVER_IP = "127.0.0.1"   # CHANGE to server's IP if using 2 machines/VMs
SERVER_PORT = 9999
TIMEOUT_SEC = 3.0

def main():
    msg = " ".join(sys.argv[1:]) or input("Enter message: ")
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(TIMEOUT_SEC)
    try:
        sock.sendto(msg.encode(), (SERVER_IP, SERVER_PORT))
        data, _ = sock.recvfrom(4096)
        print("[UDP-CLIENT] Echoed:", data.decode(errors="ignore"))
    except socket.timeout:
        print("[UDP-CLIENT] No response (timeout).")
    finally:
        sock.close()

if __name__ == "__main__":
    main()
