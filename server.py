import socket

from protocol import build_handshake, receive_handshake


HOST = "127.0.0.1"
PORT = 6881

INFO_HASH = b"A" * 20
SERVER_PEER_ID = b"S" * 20


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(5)

print("Waiting for BitTorrent client...")

conn, addr = server.accept()

print(f"Connected by {addr}")

try:

    # Receive client's handshake
    client_handshake = receive_handshake(conn, INFO_HASH)

    print("Received client handshake!")
    print("Client peer ID:", client_handshake["peer_id"])

    # Send our handshake
    response = build_handshake(INFO_HASH, SERVER_PEER_ID)

    conn.sendall(response)

    print("Server handshake sent!")

finally:
    conn.close()
    server.close()
