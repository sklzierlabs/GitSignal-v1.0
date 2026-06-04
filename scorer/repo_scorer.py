class RepoScorer():

    def score(self, repo_data):

        scores = {}

        health_score = 100
        documentation_score = 100
        contributor_score = 100

        if not repo_data["has_readme"]:
            documentation_score -= 30
            health_score -= 10

        if not repo_data["has_license"]:
            documentation_score -= 20
            health_score -= 5

        if not repo_data["has_contributing"]:
            contributor_score -= 20

        if repo_data["open_issues"] > 50:
            health_score -= 15

        if repo_data["stars"] < 10:
            health_score -= 5

        if repo_data["days_since_last_commit"] > 90:
            health_score -= 25

        if repo_data["contributors"] < 2:
            contributor_score -= 25
            health_score -= 5

        health_score = max(0, health_score)
        documentation_score = max(0, documentation_score)
        contributor_score = max(0, contributor_score)

        scores["health_score"] = health_score
        scores["documentation_score"] = documentation_score
        scores["contributor_score"] = contributor_score

        overall_score = (
            health_score * 0.40 +
            documentation_score * 0.35 +
            contributor_score * 0.25
        )

        scores["overall_score"] = overall_score

        return scores        
