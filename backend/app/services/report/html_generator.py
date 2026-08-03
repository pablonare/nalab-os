from pathlib import Path
from jinja2 import Environment, FileSystemLoader


class HTMLReportGenerator:

    @staticmethod
    def generate(results):

        template_dir = Path(__file__).parent / "templates"

        env = Environment(loader=FileSystemLoader(str(template_dir)))

        template = env.get_template("report.html")

        if "performance" in results:

            pagespeed = results["performance"]

            results["performance"] = pagespeed.performance
            results["seo"] = pagespeed.seo
            results["accessibility"] = pagespeed.accessibility
            results["best_practices"] = pagespeed.best_practices

            results["metrics"] = pagespeed.metrics


        # Generate HTML
        html = template.render(**results)


        output = Path("report.html")


        with open(output, "w", encoding="utf-8") as f:
            f.write(html)


        print(f"HTML generated: {output.resolve()}")


        return output
