from fastapi import APIRouter
from pydantic import BaseModel

from app.services.scanner.service import ScannerService


router = APIRouter(
    tags=["scanner"]
)


class ScanRequest(BaseModel):
    url: str


@router.post("/scan")
def scan_website(request: ScanRequest):

    result = ScannerService.scan(
        request.url
    )

    return result