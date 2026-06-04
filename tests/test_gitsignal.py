from unittest.mock import patch

import app
import main
from advisor.repo_advisor import RepoAdvisor
from reporter.repo_reporter import RepoReporter
from risk_assessor.repo_risk_assessor import RepoRiskAssessor
from scanner.repo_scanner import RepoScanner
from scorer.repo_scorer import RepoScorer


def sample_repo_data():
    return {
        "name": "GitSignal",
        "url": "https://github.com/example/gitsignal",
        "stars": 125,
        "open_issues": 12,
        "contributors": 4,
        "has_readme": True,
        "has_license": True,
        "has_contributing": True,
        "days_since_last_commit": 7,
    }


class FakeGitHubClient:
    def get_repo_data(self, repository_url):
        assert repository_url == "https://github.com/example/gitsignal"
        return sample_repo_data()


def test_pipeline_smoke_report_contains_expected_fields():
    scanner = RepoScanner(FakeGitHubClient())
    scorer = RepoScorer()
    risk_assessor = RepoRiskAssessor()
    advisor = RepoAdvisor()
    reporter = RepoReporter()

    repo_data = scanner.scan("https://github.com/example/gitsignal")
    scores = scorer.score(repo_data)
    risks = risk_assessor.assess_risk(repo_data, scores)
    advice = advisor.generate_advice(repo_data, scores, risks)
    report = reporter.create_report(repo_data, scores, risks, advice)

    assert isinstance(report, str)
    assert "Repository: GitSignal" in report
    assert "Issues: 12" in report
    assert "- No major risks detected" in report


def test_main_executes_end_to_end():
    with patch("builtins.input", return_value="https://github.com/example/gitsignal"):
        with patch("main.GitHubClient.get_repo_data", return_value=sample_repo_data()):
            with patch("builtins.print") as mock_print:
                main.main()

    printed_lines = [call.args[0] for call in mock_print.call_args_list]
    assert "GitSignal Initialising..." in printed_lines
    assert "Scan Complete." in printed_lines


def test_scoring_penalises_major_repository_risks():
    repo_data = sample_repo_data()
    repo_data["has_readme"] = False
    repo_data["has_license"] = False
    repo_data["has_contributing"] = False
    repo_data["contributors"] = 1
    repo_data["days_since_last_commit"] = 120
    repo_data["stars"] = 5

    scores = RepoScorer().score(repo_data)

    assert scores["health_score"] == 50
    assert scores["documentation_score"] == 50
    assert scores["contributor_score"] == 55
    assert scores["overall_score"] == 51.25


def test_streamlit_scan_helper_runs_existing_pipeline():
    with patch("app.GitHubClient.get_repo_data", return_value=sample_repo_data()):
        result = app.scan_repository("https://github.com/example/gitsignal")

    assert result["repo_data"]["name"] == "GitSignal"
    assert result["repo_data"]["open_issues"] == 12
    assert result["scores"]["overall_score"] == 100.0
    assert result["risks"] == ["No major risks detected"]
    assert "Repository: GitSignal" in result["report"]
