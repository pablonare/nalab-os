class ReportGenerator:


    def generate(self, data):

        score = data["score"]

        return {

            "summary": {

                "title": "Website Audit Report",

                "score": score["overall_score"],

                "grade": score["grade"],

                "message": self.generate_message(score)

            },


            "critical_issues": data["issues"],


            "recommendations": data["recommendations"]

        }


    def generate_message(self, score):

        if score["overall_score"] >= 90:
            return "Your website is performing very well, but there are still opportunities to improve."

        elif score["overall_score"] >= 70:
            return "Your website has some important improvement opportunities."

        else:
            return "Your website requires optimization to improve visibility and conversions."