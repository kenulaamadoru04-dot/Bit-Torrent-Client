# This is a simple TCP server that listens for incoming connections on localhost 

import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 6881))

server.listen(5)

print("Server is waiting for connections...")

conn, addr = server.accept()

print(f"Connected by {addr}")

conn.close()
server.close()


