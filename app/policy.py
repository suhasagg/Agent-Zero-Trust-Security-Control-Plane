def authorize(req,caps):
    reasons=[];needed=f"{req.action.tool}:{req.action.operation}"
    user_ok=("admin" in req.user.roles or needed in req.user.roles or req.action.operation in req.user.roles)
    cap_ok=(needed in caps or req.action.operation in caps or req.action.tool in caps)
    if not user_ok: reasons.append("USER_AUTHORITY_DENIED")
    if not cap_ok: reasons.append("DELEGATED_CAPABILITY_DENIED")
    if req.user.tenant_id!=req.agent.tenant_id: reasons.append("TENANT_MISMATCH")
    return not reasons,reasons
