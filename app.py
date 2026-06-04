import streamlit as st

from advisor.repo_advisor import RepoAdvisor
from github.github_client import GitHubClient
from reporter.repo_reporter import RepoReporter
from risk_assessor.repo_risk_assessor import RepoRiskAssessor
from scanner.repo_scanner import RepoScanner
from scorer.repo_scorer import RepoScorer


def scan_repository(repository_url):
    github_client = GitHubClient()
    scanner = RepoScanner(github_client)
    scorer = RepoScorer()
    risk_assessor = RepoRiskAssessor()
    advisor = RepoAdvisor()
    reporter = RepoReporter()

    repo_data = scanner.scan(repository_url)
    scores = scorer.score(repo_data)
    risks = risk_assessor.assess_risk(repo_data, scores)
    advice = advisor.generate_advice(repo_data, scores, risks)
    report = reporter.create_report(repo_data, scores, risks, advice)

    return {
        "repo_data": repo_data,
        "scores": scores,
        "risks": risks,
        "advice": advice,
        "report": report,
    }


def render_list_section(title, items):
    with st.container(border=True):
        st.subheader(title)
        if items:
            for item in items:
                st.markdown(f"- {item}")
        else:
            st.write("No items to display.")


def render_app():
    st.set_page_config(page_title="GitSignal", page_icon="🔎", layout="wide")

    st.title("GitSignal")
    st.caption(
        "Early Streamlit interface for trying the GitSignal repository scan "
        "workflow in the browser."
    )

    st.info(
        "GitSignal currently supports public GitHub repositories only. "
        "Private repository access is not available in this MVP."
    )

    repository_url = st.text_input(
        "Public GitHub Repository URL",
        placeholder="https://github.com/openclaw/openclaw",
    )

    if st.button("Scan Repository", type="primary"):
        if not repository_url.strip():
            st.error("Please enter a public GitHub repository URL before scanning.")
            return

        with st.spinner("Scanning repository..."):
            try:
                scan_result = scan_repository(repository_url.strip())
            except Exception:
                st.error(
                    "GitSignal could not fetch that repository. Please confirm "
                    "the URL is a public GitHub repository and that the GitHub "
                    "API is reachable from this environment."
                )
                return

        repo_data = scan_result["repo_data"]
        scores = scan_result["scores"]
        risks = scan_result["risks"]
        advice = scan_result["advice"]

        with st.container(border=True):
            st.subheader("Repository")
            st.markdown(f"**Name:** {repo_data['name']}")
            st.markdown(f"**URL:** {repo_data['url']}")

        repo_columns = st.columns(4)
        repo_columns[0].metric("Stars", repo_data["stars"])
        repo_columns[1].metric("Open Issues", repo_data["open_issues"])
        repo_columns[2].metric("Contributors", repo_data["contributors"])
        repo_columns[3].metric(
            "Days Since Last Commit",
            repo_data["days_since_last_commit"],
        )

        score_columns = st.columns(4)
        score_columns[0].metric("Health Score", scores["health_score"])
        score_columns[1].metric(
            "Documentation Score",
            scores["documentation_score"],
        )
        score_columns[2].metric("Contributor Score", scores["contributor_score"])
        score_columns[3].metric("Overall Score", scores["overall_score"])

        render_list_section("Risks", risks)
        render_list_section("Recommendations", advice)

        with st.expander("CLI Report View"):
            st.code(scan_result["report"])


if __name__ == "__main__":
    render_app()
