class ScoreCalculator:


    @staticmethod
    def calculate(performance):

        scores = {

            "performance": performance.get(
                "performance"
            ),

            "seo": performance.get(
                "seo"
            ),

            "accessibility": performance.get(
                "accessibility"
            ),

            "best_practices": performance.get(
                "best_practices"
            )

        }


        valid_scores = [
            score
            for score in scores.values()
            if score is not None
        ]


        if valid_scores:

            overall = round(
                sum(valid_scores)
                /
                len(valid_scores)
            )

        else:

            overall = None



        grade = ScoreCalculator.get_grade(
            overall
        )


        return {

            "overall_score": overall,

            "grade": grade,

            "categories": scores

        }



    @staticmethod
    def get_grade(score):

        if score is None:
            return None

        if score >= 90:
            return "A"

        if score >= 80:
            return "B"

        if score >= 70:
            return "C"

        if score >= 60:
            return "D"

        return "F"