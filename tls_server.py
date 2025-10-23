import socket, ssl

SERVER_IP = "0.0.0.0"
SERVER_PORT = 9998
BUF = 4096

def main():
    base = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    base.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    base.bind((SERVER_IP, SERVER_PORT))
    base.listen(5)
    print(f"[TLS-SERVER] Listening on {SERVER_IP}:{SERVER_PORT}")

    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

    while True:
        raw, addr = base.accept()
        print(f"[TLS-SERVER] TCP from {addr}")
        try:
            with ctx.wrap_socket(raw, server_side=True) as ssock:
                print(f"[TLS-SERVER] Secure connection → {ssock.version()} / {ssock.cipher()}")
                while True:
                    data = ssock.recv(BUF)
                    if not data:
                        break
                    ssock.sendall(data)
        except ssl.SSLError as e:
            print("SSL error:", e)
        except ConnectionResetError:
            print("Connection reset.")

if __name__ == "__main__":
    main()
