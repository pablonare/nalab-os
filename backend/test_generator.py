from app.services.report.generator import ReportGenerator


generator = ReportGenerator()

result = generator.generate({
    "score": 80,
    "issues": [
        "Slow loading speed",
        "Missing meta description"
    ]
})

print(result)