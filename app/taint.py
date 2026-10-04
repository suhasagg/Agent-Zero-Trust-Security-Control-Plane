def information_flow(req):
    reasons=[]
    untrusted=any(p.trust=="UNTRUSTED" for p in req.provenance)
    outbound=any(x in req.action.operation.lower() for x in ["send","upload","publish","transfer"])
    if untrusted and req.action.side_effect: reasons.append("UNTRUSTED_PROVENANCE_CONTROLS_SIDE_EFFECT")
    if req.action.classification in {"CONFIDENTIAL","RESTRICTED"} and outbound: reasons.append("SENSITIVE_OUTBOUND_FLOW")
    return reasons
