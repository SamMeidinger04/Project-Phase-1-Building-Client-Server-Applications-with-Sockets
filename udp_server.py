#!/usr/bin/env python3
import socket

SERVER_IP = "0.0.0.0"   # listen on all interfaces
SERVER_PORT = 9999
BUF = 4096

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.bind((SERVER_IP, SERVER_PORT))
        print(f"[UDP-SERVER] Listening on {SERVER_IP}:{SERVER_PORT}")
        while True:
            data, addr = sock.recvfrom(BUF)
            print(f"[UDP-SERVER] From {addr}: {data!r}")
            sock.sendto(data, addr)  # echo
    except KeyboardInterrupt:
        print("\n[UDP-SERVER] Shutting down.")
    finally:
        sock.close()

if __name__ == "__main__":
    main()
