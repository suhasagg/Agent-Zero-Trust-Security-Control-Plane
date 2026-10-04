import time
from app.crypto import sign
from app.config import settings
def mint(req,action_hash,caps):
    now=int(time.time())
    payload={"iss":settings.issuer,"tenant":req.user.tenant_id,"sub":req.agent.principal_id,
      "on_behalf_of":req.user.principal_id,"caps":sorted(caps),"tool":req.action.tool,
      "operation":req.action.operation,"resource":req.action.resource,"action_hash":action_hash,
      "iat":now,"exp":now+settings.capability_ttl_seconds}
    return sign(payload)
