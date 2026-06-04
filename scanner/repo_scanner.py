class RepoScanner:

    def __init__(self, github_client):
        self.github_client = github_client
        
    def scan(self, repository_url):

        repo_information = self.github_client.get_repo_data(repository_url)

        repo_data = {
            "name": repo_information["name"],
            "url": repo_information["url"],
            "stars": repo_information["stars"],
            "open_issues": repo_information["open_issues"],
            "contributors": repo_information["contributors"],
            "has_readme": repo_information["has_readme"],
            "has_license": repo_information["has_license"],
            "has_contributing": repo_information["has_contributing"],
            "days_since_last_commit": repo_information["days_since_last_commit"]
        }

        return repo_data

        