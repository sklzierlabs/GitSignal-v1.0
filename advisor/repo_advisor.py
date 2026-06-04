class RepoAdvisor:

    def generate_advice(self, repo_data, scores, risks):

        advice = []

        if scores["health_score"] < 50:
            advice.append("Needs improvement")

        if scores["documentation_score"]< 50:
            advice.append("Documentation needs enhancement")

        if scores["contributor_score"] < 50:
            advice.append("Low Contribution")

        if not repo_data["has_readme"]:
            advice.append("Repo requires a README document.")

        if not repo_data["has_license"]:
            advice.append("Repo requires a LICENSE document.")

        if not repo_data["has_contributing"]:
            advice.append("Repo requires a Contributing guide document.")


        for risk in risks:
            if "abandonment" in risk.lower():
                advice.append("Enhance recent activity to reduce abandonment risk.")

            if "documentation" in risk.lower():
                advice.append("Enhance project documentation")

            if "contributor" in risk.lower():
                advice.append("Make the project easier for contributors")

            if "backlog" in risk.lower():
                advice.append("Review and triage open issues to reduce backlog risk")  

        if not advice:
            advice.append("Repository appears to be healthy")
            advice.append("No major recommendations for this scan")

        return advice        