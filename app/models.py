import uuid
from datetime import datetime
from sqlalchemy import String,Integer,DateTime
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy.sql import func
from app.db import Base
def uid(): return uuid.uuid4()
class SecurityDecision(Base):
    __tablename__="security_decisions"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uid)
    tenant_id:Mapped[str]=mapped_column(String(128),index=True); user_id:Mapped[str]=mapped_column(String(256))
    agent_id:Mapped[str]=mapped_column(String(256),index=True); action_hash:Mapped[str]=mapped_column(String(64),index=True)
    provenance_root:Mapped[str]=mapped_column(String(64)); decision:Mapped[str]=mapped_column(String(32))
    risk:Mapped[int]=mapped_column(Integer); reasons:Mapped[list]=mapped_column(JSONB)
    policy_version:Mapped[str]=mapped_column(String(64)); created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())
class AuditNode(Base):
    __tablename__="audit_nodes"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uid)
    tenant_id:Mapped[str]=mapped_column(String(128),index=True); kind:Mapped[str]=mapped_column(String(64))
    node_hash:Mapped[str]=mapped_column(String(64),unique=True,index=True); parents:Mapped[list]=mapped_column(JSONB)
    data:Mapped[dict]=mapped_column(JSONB); created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())
