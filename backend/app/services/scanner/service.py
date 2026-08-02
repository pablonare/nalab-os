from app.services.report.generator import ReportGenerator

from app.services.scanner.fetcher import WebsiteFetcher
from app.services.scanner.seo import SEOAnalyzer
from app.services.scanner.pagespeed import PageSpeedAnalyzer
from app.services.scanner.metadata import MetadataExtractor
from app.services.scanner.contact import ContactExtractor
from app.services.scanner.technology import TechnologyDetector
from app.services.scanner.scoring import ScoreCalculator
from app.services.scanner.recommendations import RecommendationEngine


class ScannerService:


    @staticmethod
    def scan(url: str):

        # 1. Descargar HTML
        html = WebsiteFetcher.fetch(
            url
        )


        # 2. Analizar SEO
        seo = SEOAnalyzer.analyze(
            html,
            url
        )


        # 3. Analizar PageSpeed
        performance = PageSpeedAnalyzer.analyze(
            url
        )


        # 4. Calcular Score global
        score = ScoreCalculator.calculate(
            performance
        )


        # 5. Extraer Metadata
        metadata = MetadataExtractor.extract(
            html
        )


        # 6. Extraer Contacto
        contact = ContactExtractor.extract(
            html
        )


        # 7. Detectar Tecnología
        technology = TechnologyDetector.detect(
            html
        )


        # 8. Generar problemas
        issues = ScannerService.generate_issues(
            seo,
            performance
        )


        # 9. Generar recomendaciones
        recommendations = RecommendationEngine.generate(
            issues
        )


        # 10. Generar informe
        report = ReportGenerator().generate({

            "score": score,

            "issues": issues,

            "recommendations": recommendations

        })


        return {

            "url": url,

            "metadata": metadata,

            "contact": contact,

            "technology": technology,

            "seo": seo,

            "performance": performance,

            "score": score,

            "issues": issues,

            "recommendations": recommendations,

            "report": report

        }


    @staticmethod
    def generate_issues(seo, performance):

        issues = []


        # SEO - falta H1
        if seo["headings"]["h1"] == 0:

            issues.append({

                "type": "SEO",

                "severity": "high",

                "message": "No H1 heading found"

            })


        # SEO / Accessibility - imágenes sin ALT
        if seo["images"]["without_alt"] > 0:

            issues.append({

                "type": "Accessibility",

                "severity": "medium",

                "message": (
                    f'{seo["images"]["without_alt"]} images without alt text'
                )

            })


        # Performance
        if performance.get("performance") is not None:

            if performance["performance"] < 80:

                issues.append({

                    "type": "Performance",

                    "severity": "high",

                    "message": "Website performance needs improvement"

                })


        return issues