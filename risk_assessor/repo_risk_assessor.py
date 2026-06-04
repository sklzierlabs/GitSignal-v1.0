class RepoRiskAssessor:

    def assess_risk(self, repo_data, scores):

        risks = []

        if scores["health_score"] < 50:
            risks.append("Maintenance risk detected")

        if scores["documentation_score"] < 50:
            risks.append("Documentation risk detected")

        if scores["contributor_score"] < 50:
            risks.append("Contributor risk detected.")
        
        if repo_data["days_since_last_commit"] > 90:
            risks.append("Abandonment risk detected")

        if repo_data["open_issues"] > 50:
            risks.append("Backlog risk detected")

        if not repo_data["has_readme"]:
            risks.append("README documentation risk detected")

        if not repo_data["has_license"]:
            risks.append("License clarity risk detected")

        if repo_data["contributors"] < 2:
            risks.append("Bus factor risk detected")

        if not risks:
            risks.append("No major risks detected")

        return risks                