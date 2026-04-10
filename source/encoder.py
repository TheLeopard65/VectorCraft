import urllib.parse
import base64
import codecs

def encode_payload(payload: str, method: str) -> str:
    if method == "url": return urllib.parse.quote(payload)
    elif method == "base64": return base64.b64encode(payload.encode()).decode()
    elif method == "hex": return payload.encode().hex()
    elif method == "rot13": return codecs.encode(payload, 'rot_13')
    else: return payload
