from fastapi import APIRouter,Depends
from app.security import auth
from app.domain import Request
from app.engine import decide
from app.store import persist
router=APIRouter(prefix="/v1",dependencies=[Depends(auth)])
@router.post("/authorize")
async def authorize(req:Request):
    d,nodes=decide(req); await persist(req,d,nodes); return d
