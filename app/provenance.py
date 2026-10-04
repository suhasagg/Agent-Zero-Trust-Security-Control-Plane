from app.crypto import digest
def normalize(items):
    nodes=[]
    for p in items:
        d=p.model_dump()
        if not d.get("content_hash"): d["content_hash"]=digest({"origin":p.origin,"source_type":p.source_type,"lineage":p.lineage})
        d["node_hash"]=digest(d);nodes.append(d)
    root=digest(sorted(x["node_hash"] for x in nodes))
    return nodes,root
def tainted(items):
    return any(p.trust=="UNTRUSTED" and p.source_type in {"web","email","tool","file","memory","agent"} for p in items)
