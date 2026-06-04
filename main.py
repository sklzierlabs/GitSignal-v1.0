from github.github_client import GitHubClient
from scanner.repo_scanner import RepoScanner
from scorer.repo_scorer import RepoScorer
from risk_assessor.repo_risk_assessor import RepoRiskAssessor
from advisor.repo_advisor import RepoAdvisor
from reporter.repo_reporter import RepoReporter

def main():

    print("GitSignal Initialising...")

    repo_url = input("Enter GitHub repository URL: ")

    github_client = GitHubClient()

    scanner = RepoScanner(github_client)
    scorer = RepoScorer()
    risk_assessor = RepoRiskAssessor()
    advisor = RepoAdvisor()
    reporter = RepoReporter()

    repo_data = scanner.scan(repo_url) 

    scores = scorer.score(repo_data)

    risks = risk_assessor.assess_risk(repo_data, scores)

    advice = advisor.generate_advice(repo_data, scores, risks)

    report = reporter.create_report(
        repo_data, 
        scores, 
        risks, 
        advice
    )

    print(report)

    print("Scan Complete.")


if __name__ == "__main__":
   main()