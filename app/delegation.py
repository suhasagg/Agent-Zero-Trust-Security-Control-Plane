from app.config import settings
def effective(req):
    if not req.delegation: return set(req.agent.roles),[]
    reasons=[];caps=None;expected=req.user.principal_id
    for hop in sorted(req.delegation,key=lambda h:h.depth):
        if hop.depth>settings.max_delegation_depth: reasons.append("DELEGATION_DEPTH_EXCEEDED")
        if hop.from_principal!=expected: reasons.append("BROKEN_DELEGATION_CHAIN")
        expected=hop.to_principal
        caps=set(hop.capabilities) if caps is None else caps & set(hop.capabilities)
    if expected!=req.agent.principal_id: reasons.append("DELEGATION_NOT_BOUND_TO_AGENT")
    return (caps or set()) & set(req.agent.roles),reasons
