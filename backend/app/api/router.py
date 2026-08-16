from fastapi import APIRouter

# ============================================================
# RCA
# ============================================================

from app.api.rca import router as rca_router


# ============================================================
# Productivity
# ============================================================

from app.api.productivity import (
    router as productivity_router,
)

from app.api.productivity_impact import (
    router as productivity_impact_router,
)


# ============================================================
# Enterprise Business / Cost
# ============================================================

from app.api.enterprise_cost import (
    router as enterprise_cost_router,
)

from app.api.executive import (
    router as executive_router,
)


# ============================================================
# Simulation
# ============================================================

from app.api.simulation import (
    router as simulation_router,
)


# ============================================================
# ML RCA
# ============================================================

from app.api.ml_rca import (
    router as ml_rca_router,
)


# ============================================================
# Agent Workflow
# ============================================================

from app.api.agent_workflow import (
    router as agent_workflow_router,
)


# ============================================================
# Demo RCA
# ============================================================

from app.api.demo_rca import (
    router as demo_rca_router,
)


# ============================================================
# CENTRAL API ROUTER
# ============================================================

api_router = APIRouter(
    prefix="/api"
)


# ============================================================
# RCA APIs
# ============================================================

api_router.include_router(
    rca_router
)


# ============================================================
# Productivity APIs
# ============================================================

api_router.include_router(
    productivity_router
)

api_router.include_router(
    productivity_impact_router
)


# ============================================================
# Enterprise APIs
# ============================================================

api_router.include_router(
    enterprise_cost_router
)

api_router.include_router(
    executive_router
)


# ============================================================
# Simulation APIs
# ============================================================

api_router.include_router(
    simulation_router
)


# ============================================================
# ML RCA APIs
# ============================================================

api_router.include_router(
    ml_rca_router
)


# ============================================================
# Agent Workflow APIs
# ============================================================

api_router.include_router(
    agent_workflow_router
)


# ============================================================
# Demo / PoC APIs
# ============================================================

api_router.include_router(
    demo_rca_router
)