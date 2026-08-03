from pathlib import Path
from playwright.sync_api import sync_playwright


class PDFReportGenerator:

    @staticmethod
    def generate(html_file):

        html_path = Path(html_file).resolve()

        pdf_path = html_path.with_suffix(".pdf")


        with sync_playwright() as p:

            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(
                f"file://{html_path}",
                wait_until="networkidle"
            )

            # Clave: fuerza el modo "print" para que se apliquen @page y break-after
            page.emulate_media(media="print")

            page.pdf(
                path=str(pdf_path),
                format="A4",              # en vez de width/height manuales
                margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
                print_background=True,
            )


            browser.close()


        print(f"PDF generated: {pdf_path}")

        return pdf_path