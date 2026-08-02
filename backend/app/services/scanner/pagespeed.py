import os
import requests
from dotenv import load_dotenv


load_dotenv()


def get_score(categories, name):
    category = categories.get(name)

    if category and category.get("score") is not None:
        return round(category["score"] * 100)

    return None


class PageSpeedAnalyzer:

    API_URL = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
    API_KEY = os.getenv("PAGESPEED_API_KEY")


    @staticmethod
    def analyze(url: str):

        params = [
            ("url", url),
            ("strategy", "mobile"),
            ("category", "performance"),
            ("category", "accessibility"),
            ("category", "best-practices"),
            ("category", "seo"),
            ("key", PageSpeedAnalyzer.API_KEY),
        ]


        response = requests.get(
            PageSpeedAnalyzer.API_URL,
            params=params,
            timeout=60
        )


        if response.status_code != 200:
            return {
                "error": "PageSpeed API error",
                "status": response.status_code,
                "details": response.json()
            }


        data = response.json()

        lighthouse = data.get(
            "lighthouseResult",
            {}
        )


        categories = lighthouse.get(
            "categories",
            {}
        )


        print("CATEGORIES:", categories.keys())


        audits = lighthouse.get(
            "audits",
            {}
        )


        return {
            "performance": get_score(
                categories,
                "performance"
            ),

            "seo": get_score(
                categories,
                "seo"
            ),

            "accessibility": get_score(
                categories,
                "accessibility"
            ),

            "best_practices": get_score(
                categories,
                "best-practices"
            ),

            "metrics": {

                "first_contentful_paint": audits.get(
                    "first-contentful-paint",
                    {}
                ).get("displayValue"),


                "largest_contentful_paint": audits.get(
                    "largest-contentful-paint",
                    {}
                ).get("displayValue"),


                "total_blocking_time": audits.get(
                    "total-blocking-time",
                    {}
                ).get("displayValue"),


                "cumulative_layout_shift": audits.get(
                    "cumulative-layout-shift",
                    {}
                ).get("displayValue"),


                "speed_index": audits.get(
                    "speed-index",
                    {}
                ).get("displayValue"),
            }
        }