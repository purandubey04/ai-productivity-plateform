from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI

from app.api.router import api_router
from app.database.base import Base
from app.database.session import engine

# Import models so SQLAlchemy knows about them.
from app import models  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application startup/shutdown lifecycle.

    On startup:
    - Creates all SQLAlchemy tables if they do not already exist.

    On shutdown:
    - Nothing special is required currently.
    """

    Base.metadata.create_all(
        bind=engine
    )

    yield


app = FastAPI(
    title="Enterprise AI Productivity Platform",
    description=(
        "AI-powered enterprise production "
        "incident RCA and productivity "
        "measurement platform."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# API ROUTES
# ============================================================

app.include_router(
    api_router
)


# ============================================================
# ROOT
# ============================================================

@app.get(
    "/",
    tags=["System"],
)
def root():

    return {
        "application": (
            "Enterprise AI Productivity Platform"
        ),
        "status": "running",
        "version": "1.0.0",
    }


# ============================================================
# HEALTH
# ============================================================

@app.get(
    "/health",
    tags=["System"],
)
def health():

    return {
        "status": "healthy"
    }