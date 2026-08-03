from app.services.scanner.service import ScannerService 
from app.services.report.html_generator import HTMLReportGenerator
from app.services.report.pdf_generator import PDFReportGenerator



result = ScannerService.scan(
    "https://antiksurf.com"
)

# 1. Generar HTML
html_file = HTMLReportGenerator.generate(result)

# 2. Crear PDF
pdf_file = PDFReportGenerator.generate(html_file)




