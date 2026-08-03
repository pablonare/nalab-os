# from app.services.report.generator import ReportGenerator
from services.scanner.fetcher import WebsiteFetcher
from services.scanner.pagespeed import PageSpeedAnalyzer
from services.scanner.metadata import MetadataExtractor
from services.scanner.contact import ContactExtractor


class ScannerService:


    @staticmethod
    def scan(url: str):

        # 1. Descargar HTML
        html = WebsiteFetcher.fetch(
      
            url
        )

        # 2. Extraer Metadata
        metadata = MetadataExtractor.extract(
            html
        )

        # 3. Extraer Contacto
        contact = ContactExtractor.extract(
            html
        )

        # 4. Analizar PageSpeed
        performance = PageSpeedAnalyzer.analyze(
            url
        )

        return {

            "url": url,

            "metadata": metadata,

            "contact": contact,

            "performance": performance,
        }


    