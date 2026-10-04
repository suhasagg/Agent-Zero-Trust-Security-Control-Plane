from app.crypto import digest
from app.provenance import normalize
from app.delegation import effective
from app.taint import information_flow
from app.policy import authorize
from app.risk import evaluate
from app.capability import mint
from app.config import settings
from app.domain import Decision
def decide(req):
    nodes,root=normalize(req.provenance)
    caps,delegation_reasons=effective(req)
    ok,auth_reasons=authorize(req,caps)
    flow=information_flow(req)
    risk,risk_reasons=evaluate(req,flow)
    reasons=delegation_reasons+auth_reasons+risk_reasons
    ah=digest({"tenant":req.user.tenant_id,"user":req.user.principal_id,"agent":req.agent.principal_id,
      "tool":req.action.tool,"operation":req.action.operation,"resource":req.action.resource,
      "arguments":req.action.arguments,"environment":req.action.environment,"classification":req.action.classification,
      "provenance_root":root})
    if delegation_reasons or not ok: decision="DENY"
    elif "UNTRUSTED_PROVENANCE_CONTROLS_SIDE_EFFECT" in flow: decision="REPLAN"
    elif risk>=60: decision="APPROVAL";reasons.append("HITL_REQUIRED")
    else: decision="ALLOW"
    token=mint(req,ah,caps) if decision=="ALLOW" else None
    return Decision(decision=decision,risk=risk,reasons=sorted(set(reasons)),action_hash=ah,
      provenance_root=root,policy_version=settings.policy_version,capability_token=token),nodes
