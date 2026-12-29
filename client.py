import socket

from protocol import build_handshake, receive_handshake


HOST = "127.0.0.1"
PORT = 6881

INFO_HASH = b"A" * 20
CLIENT_PEER_ID = b"C" * 20


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock.connect((HOST, PORT))

print("TCP connection established!")

try:

    # Send our handshake
    handshake = build_handshake(INFO_HASH, CLIENT_PEER_ID)

    sock.sendall(handshake)

    print("Client handshake sent!")

    # Receive server handshake
    response = receive_handshake(sock, INFO_HASH)

    print("Server handshake received!")
    print("Server peer ID:", response["peer_id"])

finally:
    sock.close()
