import re
from bs4 import BeautifulSoup


class ContactExtractor:

    @staticmethod
    def extract(html: str):

        soup = BeautifulSoup(html, "html.parser")


        # =====================
        # EMAILS
        # =====================

        emails = re.findall(
            r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
            html
        )


        mailto_links = soup.find_all(
            "a",
            href=re.compile("^mailto:")
        )

        for link in mailto_links:
            email = link["href"].replace("mailto:", "")
            emails.append(email)



        # =====================
        # PHONES
        # =====================

        phones = []

        tel_links = soup.find_all(
            "a",
            href=re.compile("^tel:")
        )

        for link in tel_links:
            phone = link["href"].replace("tel:", "")
            phones.append(phone)


        text = soup.get_text(" ")

        text_phones = re.findall(
            r"\+?\d[\d\s\-]{7,}\d",
            text
        )

        phones.extend(text_phones)



        # =====================
        # SOCIAL MEDIA
        # =====================

        socials = {}

        links = soup.find_all(
            "a",
            href=True
        )


        for link in links:

            url = link["href"]


            if "instagram.com" in url:
                socials["instagram"] = url


            elif "facebook.com" in url:
                socials["facebook"] = url


            elif "linkedin.com" in url:
                socials["linkedin"] = url


            elif "tiktok.com" in url:
                socials["tiktok"] = url


            elif "youtube.com" in url:
                socials["youtube"] = url


            elif "wa.me" in url or "whatsapp" in url:
                socials["whatsapp"] = url



        return {
            "emails": list(set(emails)),
            "phones": list(set(phones)),
            "socials": socials
        }