from fastapi import FastAPI
from app.api import router
from app.db import Base,engine
app=FastAPI(title="Agent Zero-Trust Security Control Plane",version="1.0.0")
app.include_router(router)
@app.on_event("startup")
async def startup():
    async with engine.begin() as c: await c.run_sync(Base.metadata.create_all)
@app.get("/health")
async def health(): return {"status":"ok","service":"agent-zero-trust-security-control-plane"}
