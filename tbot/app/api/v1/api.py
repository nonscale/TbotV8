from fastapi import APIRouter

from tbot.app.api.v1.endpoints import strategies

api_router = APIRouter()
api_router.include_router(strategies.router, prefix="/strategies", tags=["strategies"])
