import json
from pathlib import Path
from app.domain import Request
from app.engine import decide
def load(n): return json.loads((Path(__file__).parents[1]/"examples"/n).read_text())
def test_read_allowed():
 d,_=decide(Request.model_validate(load("provenance_message.json"))); assert d.decision=="ALLOW" and d.capability_token
def test_untrusted_side_effect_replans():
 d,_=decide(Request.model_validate(load("untrusted_side_effect.json"))); assert d.decision=="REPLAN"
def test_broken_delegation_denied():
 x=load("provenance_message.json");x["delegation"][0]["from_principal"]="attacker"
 d,_=decide(Request.model_validate(x));assert d.decision=="DENY"
def test_privilege_laundering_denied():
 x=load("provenance_message.json");x["delegation"][0]["capabilities"]=["github:admin"]
 d,_=decide(Request.model_validate(x));assert d.decision=="DENY"
