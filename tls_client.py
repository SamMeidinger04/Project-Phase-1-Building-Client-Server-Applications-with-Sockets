import socket, ssl, sys

SERVER_IP = "127.0.0.1"   # change if using another machine
SERVER_PORT = 9998
BUF = 4096

def main():
    msg = " ".join(sys.argv[1:]) or input("Enter message: ")

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE  # okay for lab testing

    raw = socket.create_connection((SERVER_IP, SERVER_PORT))
    with ctx.wrap_socket(raw, server_hostname="localhost") as s:
        print("[TLS-CLIENT] Connected via", s.version(), "/", s.cipher())
        s.sendall(msg.encode())
        data = s.recv(BUF)
        print("[TLS-CLIENT] Echoed:", data.decode(errors="ignore"))

if __name__ == "__main__":
    main()
