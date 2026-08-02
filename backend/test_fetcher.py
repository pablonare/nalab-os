from app.services.scanner.service import ScannerService


url = "https://antiksurf.com"


result = ScannerService.scan(url)


print(result)