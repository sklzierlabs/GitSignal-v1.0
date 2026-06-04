# models.py

class RepoData:

    def __init__(
        self,
        name,
        url,
        stars,
        open_issues,
        contributors,
        has_readme,
        has_license,
        has_contributing,
        days_since_last_commit
    ):
        self.name = name
        self.url = url
        self.stars = stars
        self.open_issues = open_issues
        self.contributors = contributors
        self.has_readme = has_readme
        self.has_license = has_license
        self.has_contributing = has_contributing
        self.days_since_last_commit = days_since_last_commit


class Scores:

    def __init__(
        self,
        health_score,
        documentation_score,
        contributor_score,
        overall_score
    ):
        self.health_score = health_score
        self.documentation_score = documentation_score
        self.contributor_score = contributor_score
        self.overall_score = overall_score


class Risk:

    def __init__(self, description):
        self.description = description


class Advice:

    def __init__(self, recommendation):
        self.recommendation = recommendation