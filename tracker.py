import os, urllib.parse, urllib.request

def announce(torrent, info_hash, total_lenth):
    peer_id = b"-PY0001-" + os.urandom(12)
    params = {
        "info_hash":info_hash,
        "peer_id": peer_id,
        "port": 6881,
        "uploaded": 0,
        "downloaded": 0,
        "left": total_lenth,
        "compact": 1
    }