from app.db import Session
from app.models import SecurityDecision,AuditNode
async def persist(req,d,nodes):
    async with Session.begin() as s:
        s.add(SecurityDecision(tenant_id=req.user.tenant_id,user_id=req.user.principal_id,agent_id=req.agent.principal_id,
          action_hash=d.action_hash,provenance_root=d.provenance_root,decision=d.decision,risk=d.risk,
          reasons=d.reasons,policy_version=d.policy_version))
        for n in nodes:
            s.add(AuditNode(tenant_id=req.user.tenant_id,kind="PROVENANCE",node_hash=n["node_hash"],
              parents=n.get("parent_hashes",[]),data=n))
