from bs4 import BeautifulSoup
from urllib.parse import urljoin
import requests


class SEOAnalyzer:

    @staticmethod
    def check_file(url, filenames):

            for filename in filenames:

                try:
                    full_url = urljoin(
                        url + "/",
                        filename
                    )

                    response = requests.get(
                        full_url,
                        timeout=10,
                        allow_redirects=True
                    )

                    print(
                        "CHECK:",
                        full_url,
                        response.status_code
                    )

                    if response.ok:
                        return True

                except Exception as e:
                    print(
                        "ERROR:",
                        e
                    )

            return False


    @staticmethod
    def analyze(html: str, url: str):

        soup = BeautifulSoup(
            html,
            "html.parser"
        )


        # TITLE

        title = None

        if soup.title:
            title = soup.title.text.strip()



        # META DESCRIPTION

        description = None

        meta_description = soup.find(
            "meta",
            attrs={
                "name": "description"
            }
        )

        if meta_description:
            description = meta_description.get(
                "content"
            )



        # HEADINGS

        h1 = soup.find_all("h1")
        h2 = soup.find_all("h2")



        # IMAGES

        images = soup.find_all("img")

        images_without_alt = [
            img.get("src")
            for img in images
            if not img.get("alt")
        ]



        # CANONICAL

        canonical = soup.find(
            "link",
            rel="canonical"
        )



        return {

            "title": {
                "value": title,
                "length": len(title) if title else 0
            },


            "description": {
                "value": description,
                "length": len(description)
                if description else 0
            },


            "headings": {

                "h1": len(h1),

                "h2": len(h2)

            },


            "images": {

                "total": len(images),

                "without_alt": len(
                    images_without_alt
                )

            },


            "technical": {

                "canonical": bool(canonical),

                "robots": SEOAnalyzer.check_file(
                    url,
                    ["robots.txt"]
                ),

                "sitemap": SEOAnalyzer.check_file(
                    url,
                    ["sitemap.xml"]
                )

            }

        }
        