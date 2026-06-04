import requests
from datetime import datetime, timezone


class GitHubClient:

    def get_repo_data(self, repository_url):
        owner, repo = self.extract_owner_and_repo(repository_url)

        repo_api_url = f"https://api.github.com/repos/{owner}/{repo}"

        response = requests.get(repo_api_url)

        if response.status_code != 200:
            raise Exception("Failed to fetch repository data from GitHub.")

        repo_response = response.json()

        contributors_count = self.get_contributors_count(owner, repo)
        has_readme = self.check_file_exists(owner, repo, "README.md")
        has_license = self.check_file_exists(owner, repo, "LICENSE")
        has_contributing = self.check_file_exists(owner, repo, "CONTRIBUTING.md")
        days_since_last_commit = self.get_days_since_last_commit(owner, repo)

        repo_information = {
            "name": repo_response["name"],
            "url": repo_response["html_url"],
            "stars": repo_response["stargazers_count"],
            "open_issues": repo_response["open_issues_count"],
            "contributors": contributors_count,
            "has_readme": has_readme,
            "has_license": has_license,
            "has_contributing": has_contributing,
            "days_since_last_commit": days_since_last_commit
        }

        return repo_information

    def extract_owner_and_repo(self, repository_url):
        cleaned_url = repository_url.replace("https://github.com/", "")
        parts = cleaned_url.split("/")

        owner = parts[0]
        repo = parts[1]

        return owner, repo

    def check_file_exists(self, owner, repo, filename):
        file_url = f"https://api.github.com/repos/{owner}/{repo}/contents/{filename}"

        response = requests.get(file_url)

        return response.status_code == 200

    def get_contributors_count(self, owner, repo):
        contributors_url = f"https://api.github.com/repos/{owner}/{repo}/contributors"

        response = requests.get(contributors_url)

        if response.status_code != 200:
            return 0

        contributors = response.json()

        return len(contributors)

    def get_days_since_last_commit(self, owner, repo):
        commits_url = f"https://api.github.com/repos/{owner}/{repo}/commits"

        response = requests.get(commits_url)

        if response.status_code != 200:
            return 999

        commits = response.json()

        if not commits:
            return 999

        latest_commit_date = commits[0]["commit"]["committer"]["date"]

        latest_commit_datetime = datetime.fromisoformat(
            latest_commit_date.replace("Z", "+00:00")
        )

        current_datetime = datetime.now(timezone.utc)

        difference = current_datetime - latest_commit_datetime

        return difference.days