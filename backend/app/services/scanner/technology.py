import re


class TechnologyDetector:

    @staticmethod
    def detect(html: str):

        html_lower = html.lower()

        technologies = []
        analytics = []


        # React
        if (
            "__react" in html_lower
            or "reactroot" in html_lower
            or "data-reactroot" in html_lower
        ):
            technologies.append("React")


        # Next.js
        if (
            "__next_data__" in html_lower
            or "/_next/" in html_lower
        ):
            technologies.append("Next.js")


        # Vue
        if (
            "__vue__" in html_lower
            or "v-bind" in html_lower
        ):
            technologies.append("Vue.js")


        # WordPress
        if "wp-content" in html_lower:
            technologies.append("WordPress")


        # Shopify
        if "cdn.shopify.com" in html_lower:
            technologies.append("Shopify")


        # Webflow
        if "webflow" in html_lower:
            technologies.append("Webflow")


        # Analytics
        if "googletagmanager" in html_lower:
            analytics.append(
                "Google Tag Manager"
            )


        if (
            "gtag("
            in html_lower
            or "google-analytics"
            in html_lower
        ):
            analytics.append(
                "Google Analytics"
            )


        return {
            "technologies": technologies,
            "analytics": analytics
        }