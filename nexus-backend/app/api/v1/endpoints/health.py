from fastapi import APIRouter
from app.core.config import settings

router=APIRouter()

@router.get("/health")
async def healthy():
    return{
        'status':"healthy"
    }