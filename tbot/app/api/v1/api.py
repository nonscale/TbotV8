from fastapi import APIRouter

from tbot.app.api.v1.endpoints import strategies, scans

api_router = APIRouter()
api_router.include_router(strategies.router, prefix="/strategies", tags=["strategies"])
api_router.include_router(scans.router, prefix="/scans", tags=["scans"])
