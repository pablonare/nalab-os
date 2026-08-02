from app.services.scanner.service import ScannerService


result = ScannerService.scan(
    "https://antiksurf.com"
)


print(result["report"])