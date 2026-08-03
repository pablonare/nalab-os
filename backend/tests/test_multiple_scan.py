import json

from app.services.scanner.service import ScannerService


with open(
    "tests/websites.json",
    "r"
) as file:

    websites = json.load(file)



for website in websites:

    print("\n======================")
    print(
        website["name"]
    )
    print(
        website["url"]
    )
    print("======================")


    try:

        result = ScannerService.scan(
            website["url"]
        )


        print(
            "Score:",
            result["score"]["overall_score"]
        )


        print(
            "Grade:",
            result["score"]["grade"]
        )


        print(
            "Issues:",
            len(result["issues"])
        )


        print(
            "Emails:",
            result["contact"]["emails"]
        )


    except Exception as e:

        print(
            "ERROR:",
            str(e)
        )