# extrae título y descripción.
from bs4 import BeautifulSoup


class MetadataExtractor:

    @staticmethod
    def extract(html: str):

        soup = BeautifulSoup(html, "html.parser")

        return {
            "title": (
                " ".join(soup.title.text.split())
                if soup.title
                else None
            ),

            "description": (
                soup.find("meta", attrs={"name": "description"})
                .get("content")
                if soup.find("meta", attrs={"name": "description"})
                else None
            ),

            "og_title": (
                soup.find("meta", property="og:title")
                .get("content")
                if soup.find("meta", property="og:title")
                else None
            ),

            "og_description": (
                soup.find("meta", property="og:description")
                .get("content")
                if soup.find("meta", property="og:description")
                else None
            ),

            "og_image": (
                soup.find("meta", property="og:image")
                .get("content")
                if soup.find("meta", property="og:image")
                else None
            ),
        }