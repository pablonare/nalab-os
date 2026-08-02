from fastapi import APIRouter
from fastapi.responses import FileResponse

from app.services.scanner.service import ScannerService
from app.services.report.pdf_generator import PDFReportGenerator


router = APIRouter()


@router.post("/report")
def generate_report(url: str):

    result = ScannerService.scan(url)


    report_data = {

        "company": result["metadata"].get(
            "title",
            "Website Audit"
        ),

        "website": result["url"],

        "score": result["score"],

        "issues": result["issues"],

        "recommendations": result["recommendations"],

        "contact": result["contact"]

    }


    filename = "website_audit.pdf"


    PDFReportGenerator().generate(
        report_data,
        filename
    )


    return FileResponse(
        filename,
        media_type="application/pdf",
        filename=filename
    )