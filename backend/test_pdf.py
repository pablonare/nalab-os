from app.services.scanner.service import ScannerService
from app.services.report.pdf_generator import PDFReportGenerator


result = ScannerService.scan(
    "https://antiksurf.com"
)


report_data = {

    "company": "Antik Surf Club",

    "website": result["url"],

    "score": result["score"],

    "issues": result["issues"],

    "recommendations": result["recommendations"],

    "contact": result["contact"]

}


pdf = PDFReportGenerator().generate(
    report_data,
    "antik_audit.pdf"
)


print(
    f"PDF created: {pdf}"
)