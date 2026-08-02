class RecommendationEngine:


    @staticmethod
    def generate(issues):

        recommendations = []


        for issue in issues:


            if issue["message"] == "No H1 heading found":

                recommendations.append({

                    "title": "Improve SEO structure",

                    "impact": "High",

                    "description":
                    "Your website does not have a main heading. Adding an H1 helps search engines understand your content."

                })


            elif "without alt text" in issue["message"]:

                recommendations.append({

                    "title": "Improve image accessibility",

                    "impact": "Medium",

                    "description":
                    "Some images are missing alternative text, which affects SEO and accessibility."

                })


            elif issue["type"] == "Performance":

                recommendations.append({

                    "title": "Improve website speed",

                    "impact": "High",

                    "description":
                    "Your website loading speed can be improved to provide a better user experience."

                })


        return recommendations