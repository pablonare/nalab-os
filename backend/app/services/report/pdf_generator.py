from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors


NALAB_GREEN = colors.HexColor("#0B3D2E")
NALAB_BG = colors.HexColor("#F7F7F2")


class PDFReportGenerator:


    def generate(
        self,
        report_data,
        filename="website_audit.pdf"
    ):


        document = SimpleDocTemplate(
            filename,
            pagesize=A4
        )


        styles = getSampleStyleSheet()


        title_style = ParagraphStyle(
            "TitleNALAB",
            parent=styles["Title"],
            fontSize=26,
            textColor=NALAB_GREEN,
            spaceAfter=25
        )


        heading_style = ParagraphStyle(
            "HeadingNALAB",
            parent=styles["Heading2"],
            fontSize=16,
            textColor=NALAB_GREEN,
            spaceBefore=15,
            spaceAfter=10
        )


        score_style = ParagraphStyle(
            "Score",
            parent=styles["Heading1"],
            fontSize=45,
            textColor=NALAB_GREEN,
            alignment=1
        )


        body_style = styles["BodyText"]


        elements = []


        # DATA

        company = report_data["company"]
        website = report_data["website"]

        score = report_data["score"]

        issues = report_data["issues"]

        recommendations = report_data["recommendations"]

        contact = report_data["contact"]


        # ======================
        # PAGE 1 COVER
        # ======================


        elements.append(
            Paragraph(
                "NALAB SOLUTIONS",
                title_style
            )
        )


        elements.append(
            Spacer(1,60)
        )


        elements.append(
            Paragraph(
                "WEBSITE AUDIT REPORT",
                heading_style
            )
        )


        elements.append(
            Spacer(1,20)
        )


        elements.append(
            Paragraph(
                company,
                styles["Heading1"]
            )
        )


        elements.append(
            Paragraph(
                website,
                body_style
            )
        )


        elements.append(
            Spacer(1,25)
        )


        # Client contact

        emails = contact.get("emails", [])
        phones = contact.get("phones", [])
        socials = contact.get("socials", {})


        contact_text = f"""
        <b>Business Information</b>
        <br/><br/>

        Email:
        {emails[0] if emails else "Not found"}

        <br/>

        Phone:
        {phones[0] if phones else "Not found"}

        <br/>

        Instagram:
        {socials.get("instagram","Not found")}
        """


        elements.append(
            Paragraph(
                contact_text,
                body_style
            )
        )


        elements.append(
            Spacer(1,50)
        )


        elements.append(
            Paragraph(
                "WEBSITE SCORE",
                heading_style
            )
        )


        elements.append(
            Paragraph(
                f"{score['overall_score']}/100",
                score_style
            )
        )


        elements.append(
            Paragraph(
                f"Grade: {score['grade']}",
                body_style
            )
        )


        elements.append(
            PageBreak()
        )


        # ======================
        # PAGE 2 ANALYSIS
        # ======================


        elements.append(
            Paragraph(
                "Website Analysis",
                title_style
            )
        )


        table_data = [
            [
                "Category",
                "Score"
            ]
        ]


        for key,value in score["categories"].items():

            table_data.append(
                [
                    key.replace("_"," ").title(),
                    f"{value}/100"
                ]
            )


        table = Table(
            table_data
        )


        table.setStyle(
            TableStyle(
                [
                    (
                        "GRID",
                        (0,0),
                        (-1,-1),
                        0.5,
                        colors.grey
                    ),

                    (
                        "BACKGROUND",
                        (0,0),
                        (-1,0),
                        NALAB_GREEN
                    )
                ]
            )
        )


        elements.append(table)


        elements.append(
            Spacer(1,30)
        )


        elements.append(
            Paragraph(
                "Key Opportunities",
                heading_style
            )
        )


        for issue in issues:

            elements.append(
                Paragraph(
                    f"""
                    <b>{issue['type']}</b>

                    <br/>

                    Priority:
                    {issue['severity']}

                    <br/>

                    {issue['message']}
                    """,
                    body_style
                )
            )


            elements.append(
                Spacer(1,15)
            )


        elements.append(
            Spacer(1, 100)
        )

        elements.append(
            PageBreak()
        )


        # ======================
        # PAGE 3 CTA
        # ======================


        elements.append(
            Paragraph(
                "Recommended Improvements",
                title_style
            )
        )


        for item in recommendations:

            elements.append(
                Paragraph(
                    f"""
                    <b>{item['title']}</b>

                    <br/>

                    Impact:
                    {item['impact']}

                    <br/>

                    {item['description']}
                    """,
                    body_style
                )
            )

            elements.append(
                Spacer(1,15)
            )


        elements.append(
            Spacer(1,30)
        )


        elements.append(
            Paragraph(
                "HOW NALAB CAN HELP",
                heading_style
            )
        )


        elements.append(
            Paragraph(
                """
                NALAB Solutions creates modern,
                fast and conversion-focused websites.

                We help businesses improve:
                <br/><br/>

                • Online visibility<br/>
                • Website performance<br/>
                • Customer conversions
                """,
                body_style
            )
        )


        elements.append(
            Spacer(1,30)
        )


        elements.append(
            Paragraph(
                """
                CONTACT NALAB

                <br/><br/>

                ✉ hello@nalabsolutions.com

                <br/>

                🌐 nalabsolutions.com
                """,
                body_style
            )
        )


        document.build(
            elements
        )


        return filename