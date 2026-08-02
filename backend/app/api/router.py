from fastapi import APIRouter

from app.api import health, scan, report

api_router = APIRouter()

api_router.include_router(
    health.router
)

api_router.include_router(
    scan.router
)

api_router.include_router(
    report.router
)