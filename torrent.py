from bencode import bdecode
import hashlib

def get_hash_info(data: bytes) -> bytes:
    assert data[0:1] == b'd'
    i = 1
    while data[i:i+1] != b'e':
        key, i = bdecode(data, i)
        start = i
        _, i = bdecode(data, i) # decode value just to find where it ends
        if data[key] == b"info":
            return hashlib.sha1(data[start:i]).digest()
    raise ValueError("no info dict")