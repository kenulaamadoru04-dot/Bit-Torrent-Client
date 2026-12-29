PROTOCOL = b"BitTorrent protocol"

def build_handshake(info_hash: bytes, peer_id: bytes) -> bytes:
    if len(info_hash) != 20:
        raise ValueError("info hash must be exactly 20 bytes")

    if len(peer_id) != 20:
        raise ValueError("info hash must be exactly 20 bytes")

    pstrlen = bytes([len(PROTOCOL)])

    reserved = b"\x00" * 8 

    handshake = (pstrlen + PROTOCOL + reserved + info_hash + peer_id)

    return handshake


info_hash = b"A" * 20
peer_id = b"B" * 20

handshake = build_handshake(info_hash, peer_id)

print(len(handshake))



def recv_exactly(sock, n):

    data = bytearray()

    while len(data) < n:

        chunk = sock.recv(n - len(data))

        if not chunk:
            raise ConnectionError("Peer closed the connection")

        data.extend(chunk)

    return bytes(data)


def receive_handshake(sock, expected_info_hash):

    # Read the first byte
    pstrlen = recv_exactly(sock, 1)[0]

    # Read the protocol identifier
    pstr = recv_exactly(sock, pstrlen)

    if pstr != PROTOCOL:
        raise ValueError("Invalid protocol identifier")

    # Read reserved bytes
    reserved = recv_exactly(sock, 8)

    # Read info hash
    info_hash = recv_exactly(sock, 20)

    if info_hash != expected_info_hash:
        raise ValueError("Info hash mismatch")

    # Read peer ID
    peer_id = recv_exactly(sock, 20)

    return {
        "reserved": reserved,
        "info_hash": info_hash,
        "peer_id": peer_id
    }
