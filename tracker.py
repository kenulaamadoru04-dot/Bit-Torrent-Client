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
    encoded_params = urllib.parse.urlencode(params) #By this function we can convert parameters into url query parameteres.

    tracker_url = torrent[b'announce'].decode("utf-8")

    separator = "&" if "?" in tracker_url else "?"

    url = tracker_url + separator + encoded_params

    request = urllib.request.Request(url) 

    with urllib.request.urlopen(request, timeout=15) as response:
        response_data = response.read()
        return response_data

    tracker_response, _ = bdecode(response_data)

    if b"failure reason" in tracker_response:
        raise Exception(
            tracker_response[b"failure reason"].decode()
        )

    return tracker_response



