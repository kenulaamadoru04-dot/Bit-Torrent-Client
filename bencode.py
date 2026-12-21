import hashlib

def bdecode(data:bytes, i: int = 0):
    """This returns (value, next index)"""
    c = data[i:i+1]
    if c == b'i':
        end = data.index(b'e', i)
        return int(data[i+1:end]), end + 1
    if c == b'l':
        i += 1
        out = []
        while data[i:i+1] != b'e':
            v, i = bdecode(data, i)
            out.append(v)
        return out, i + 1
    if c == b'd':
        i += 1
        out = {}
        while data[i:i+1] != b'e':
            k, i = bdecode(data, i)
            v, i = bdecode(data, i)
            out[k] = v
        return out, i + 1
    if c.isdigit():
        colon = data.index(b':', i)
        n = int(data[i:colon])
        start = colon + 1
        return data[start:start + n], start + n
    raise ValueError(f"bad bencode at {i}")

# with open("../ubuntu-26.04.1-desktop-amd64.iso.torrent", mode='rb') as file:
#     data = file.read()
# torrent , _ = bdecode(data)
# print(torrent[b"announce"])
# print(torrent[b"info"][b"name"])

