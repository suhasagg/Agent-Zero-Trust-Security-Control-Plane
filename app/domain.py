from pydantic import BaseModel,Field
from typing import Literal,Any
class Identity(BaseModel):
    tenant_id:str; principal_id:str; kind:Literal["human","agent","tool"]; roles:list[str]=Field(default_factory=list)
class DelegationHop(BaseModel):
    from_principal:str; to_principal:str; capabilities:list[str]; purpose:str; depth:int
class Provenance(BaseModel):
    origin:str; source_type:Literal["user","system","web","email","memory","tool","agent","file"]
    trust:Literal["TRUSTED","UNTRUSTED","UNKNOWN"]; lineage:list[str]=Field(default_factory=list)
    parent_hashes:list[str]=Field(default_factory=list); content_hash:str|None=None
class Action(BaseModel):
    tool:str; operation:str; resource:str; arguments:dict[str,Any]=Field(default_factory=dict)
    environment:Literal["dev","test","staging","production"]="dev"
    classification:Literal["PUBLIC","INTERNAL","CONFIDENTIAL","RESTRICTED"]="INTERNAL"
    side_effect:bool=False
class Request(BaseModel):
    user:Identity; agent:Identity; delegation:list[DelegationHop]=Field(default_factory=list)
    provenance:list[Provenance]=Field(default_factory=list); action:Action
class Decision(BaseModel):
    decision:Literal["ALLOW","DENY","REPLAN","APPROVAL"]; risk:int; reasons:list[str]
    action_hash:str; provenance_root:str; policy_version:str; capability_token:str|None=None
