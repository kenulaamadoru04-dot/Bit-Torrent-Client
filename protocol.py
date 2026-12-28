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