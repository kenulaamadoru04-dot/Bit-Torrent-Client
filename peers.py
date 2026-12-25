import socket
import struct

def decode_compact_peers(peers: bytes):

    if len(peers) % 6 != 0:
        raise ValueError("Invalid peers length")
    result = []

    for i in range(0, len(peers), 6):
        ip_bytes = peers[i:i+4]
        port_bytes = peers[i+4:i+6]
        ip = socket.inet_ntoa(ip_bytes) # Convert the 4 bytes to an IP address string
        port = struct.unpack("!H", port_bytes)[0] # Convert the 2 bytes to a port number
        result.append((ip, port)) 

    return result

# Sample compact peer information

# sample_peers = (
#     bytes([192, 168, 1, 10, 26, 225]) +
#     bytes([10, 0, 0, 5, 200, 213]) +
#     bytes([172, 16, 0, 20, 31, 144])
# )

# # Decode peers
# decoded = decode_compact_peers(sample_peers)

# # Display results
# for ip, port in decoded:
#     print(f"IP: {ip}, Port: {port}")

def connect_to_peer(ip: str, port: int):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(5)  # Set a timeout for the connection attempt

    try:
        sock.connect((ip, port))
        print(f"Successfully connected to {ip}:{port}")

        return sock
    except (socket.timeout, OSError) as e:
        print(f"Connection Failed: {e}")
        sock.close()
        return None
   
if __name__ == "__main__":

    peer_ip = "127.0.0.1"
    peer_port = 6881

    connection = connect_to_peer(peer_ip, peer_port)

    if connection:
        connection.close()


