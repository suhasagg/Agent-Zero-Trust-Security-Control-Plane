import hashlib,json,hmac,base64,time
from app.config import settings
def canonical(x): return json.dumps(x,sort_keys=True,separators=(",",":"))
def digest(x): return hashlib.sha256(canonical(x).encode()).hexdigest()
def sign(payload):
    body=canonical(payload).encode()
    sig=hmac.new(settings.api_key.encode(),body,hashlib.sha256).digest()
    return base64.urlsafe_b64encode(body).decode().rstrip("=")+"."+base64.urlsafe_b64encode(sig).decode().rstrip("=")
