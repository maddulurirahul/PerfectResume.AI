from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

import config
from backend.routes.status import router as status_router


app = FastAPI(
    title=config.APP_NAME,
    description="Phase 1 foundation for ResumeScore.AI",
    version=config.APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "path": str(request.url.path)},
    )


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": f"Welcome to {config.APP_NAME}"}


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy", "service": config.APP_NAME}


app.include_router(status_router, prefix="/api/v1")
