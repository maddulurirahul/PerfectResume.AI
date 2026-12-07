from fastapi import APIRouter

import config


router = APIRouter(tags=["status"])


@router.get("/status")
async def status() -> dict[str, str]:
    return {
        "application": config.APP_NAME,
        "version": config.APP_VERSION,
        "status": "operational",
    }
