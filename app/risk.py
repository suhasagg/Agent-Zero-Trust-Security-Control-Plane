def evaluate(req,flow):
    s=0;reasons=list(flow);a=req.action
    if a.side_effect:s+=20
    if a.environment=="production" and a.side_effect:s+=25
    if any(x in a.operation.lower() for x in ["delete","drop","destroy","execute","credential","transfer"]):s+=25
    if a.classification=="CONFIDENTIAL":s+=10
    if a.classification=="RESTRICTED":s+=20
    if "UNTRUSTED_PROVENANCE_CONTROLS_SIDE_EFFECT" in flow:s+=30
    return min(100,s),reasons
