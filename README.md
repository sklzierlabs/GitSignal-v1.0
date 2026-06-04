# GitSignal

GitSignal is a Python repository intelligence tool with a working CLI and an early Streamlit dashboard for quickly assessing the visible quality of public GitHub repositories through repository health scoring, risk detection, and recommendation generation.

## Status

- Status: CLI MVP
- Language: Python
- Tests: Passing
- Scope: Public Repositories

## Project Summary

GitSignal is for developers, maintainers, contributors, and reviewers who want a fast command-line view of repository quality before spending time digging through a project manually. It scans a public GitHub repository, extracts a small set of maintenance and documentation signals, scores the repository, flags visible risks, and prints a readable report.

## What GitSignal Does

GitSignal accepts a public GitHub repository URL, pulls repository metadata from the GitHub API, and produces a terminal report covering:

- Repository basics such as stars and open issues
- Health, documentation, and contributor scores
- Common maintenance and documentation risks
- Simple recommendations based on the detected signals

## Why GitSignal Exists

GitHub repositories expose useful maintenance signals, but reviewing them manually takes time. A developer often has to click through issues, recent activity, repository docs, and contributor signals just to form a first impression.

GitSignal exists to make that first pass faster. It provides a CLI-based assessment of repository health, documentation quality, contributor readiness, and visible risk indicators so a reviewer can get a practical snapshot in one run.

## Why It Is Useful

GitSignal is useful when you want a lightweight snapshot of a repository before contributing to it, depending on it, or reviewing it for quality signals. It gives a quick CLI-first summary without requiring a browser-based dashboard.

## Features

- Scan public GitHub repositories from the terminal
- Try the same repository scan flow through a simple Streamlit dashboard
- Score repository health, documentation, and contributor readiness
- Flag risks such as stale activity, backlog pressure, missing documentation, and low contributor count
- Generate human-readable recommendations
- Save output as plain text for review or sharing

## How It Works

The current pipeline is:

`main.py` -> `GitHubClient` -> `RepoScanner` -> `RepoScorer` -> `RepoRiskAssessor` -> `RepoAdvisor` -> `RepoReporter`

At a high level:

1. `GitHubClient` fetches public repository data from the GitHub API.
2. `RepoScanner` normalizes the fields used by the rest of the pipeline.
3. `RepoScorer` calculates health, documentation, contributor, and overall scores.
4. `RepoRiskAssessor` identifies visible risks from the scanned data.
5. `RepoAdvisor` turns those risks into simple recommendations.
6. `RepoReporter` formats the final terminal report.

## Installation

Requirements:

- Python 3.9+
- Network access to `api.github.com`

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## How To Run

Start the CLI:

```bash
python3 main.py
```

When prompted, enter a public GitHub repository URL such as:

```text
https://github.com/openclaw/openclaw
```

Start the Streamlit dashboard:

```bash
streamlit run app.py
```

The dashboard is an early interface for easier testing and review. It uses the same GitSignal pipeline as the CLI and is intended to make the MVP easier to try in a browser during evaluation.

## Example Command

```bash
python3 main.py
```

Example interactive input:

```text
Enter GitHub repository URL: https://github.com/pallets/flask
```

Dashboard command:

```bash
streamlit run app.py
```

## Example Output

Example report excerpt from a real scan of `https://github.com/octocat/Hello-World`:

```text
====================
GITSIGNAL REPORT
====================

Repository: Hello-World
URL: https://github.com/octocat/Hello-World
Stars: 3612
Issues: 5984

SCORES
--------------------
Health Score: 45
Documentation Score: 50
Contributor Score: 80
Overall Score: 55.5

RISKS
--------------------
- Maintenance risk detected
- Abandonment risk detected
- Backlog risk detected
- README documentation risk detected
- License clarity risk detected

RECOMMENDATIONS
-----------------------
- Needs improvement
- Repo requires a README document.
- Repo requires a LICENSE document.
- Repo requires a Contributing guide document.
- Enhance recent activity to reduce abandonment risk.
- Review and triage open issues to reduce backlog risk
- Enhance project documentation
```

## Proof Of Usage

GitSignal has been tested against real public repositories, and the saved reports in `examples/` are included as proof of usage.

These files exist to demonstrate that:

- The tool exists
- The tool runs
- The tool produces output
- The tool has been tested

This allows a reviewer to inspect real output without needing to run the software first.

Saved reports:

- [examples/openclaw_report.txt](examples/openclaw_report.txt)
- [examples/train_llm_from_scratch_report.txt](examples/train_llm_from_scratch_report.txt)
- [examples/example_small_repo_report.txt](examples/example_small_repo_report.txt)
- [examples/example_medium_repo_report.txt](examples/example_medium_repo_report.txt)
- [examples/example_large_repo_report.txt](examples/example_large_repo_report.txt)

These reports were generated from:

- `https://github.com/openclaw/openclaw`
- `https://github.com/FareedKhan-dev/train-llm-from-scratch`
- `https://github.com/octocat/Hello-World`
- `https://github.com/pallets/flask`
- `https://github.com/microsoft/vscode`

## Repository Quality

This repository includes the core files expected for a small developer tool MVP:

- `README.md` explains what GitSignal is, how it works, and how to run it
- `app.py` provides a simple Streamlit dashboard for browser-based testing of the existing pipeline
- `requirements.txt` provides the Python dependency list needed to install and run the CLI
- `tests/` contains automated checks for the current MVP behavior
- `examples/` contains saved reports from real public repository scans for quick review

## Testing

Run the test suite with:

```bash
python3 -m pytest -q
```

## Privacy Note

GitSignal currently performs unauthenticated scans against public GitHub repositories only. It does not bypass private repository access and does not provide private repository visibility without future authentication support.

## Current Limitations

- Public repositories only
- No authentication flow for private repositories or higher API rate limits
- Relies on live GitHub API availability
- File checks currently look for specific filenames such as `README.md`, `LICENSE`, and `CONTRIBUTING.md`
- Output is terminal-focused and not yet exported as structured JSON or HTML

## Submission Note

GitSignal is currently a CLI MVP focused on repository intelligence and repository quality assessment. It is intentionally small in scope and designed to demonstrate a working command-line workflow, real repository scanning, documented usage, and test coverage.

Potential future directions may include:

- GitHub App integration
- Historical repository tracking
- Additional scoring signals
- Richer reporting formats

## Future Roadmap

- Add optional authentication support for authenticated GitHub API usage
- Improve file detection for alternate documentation and license filenames
- Expand scoring heuristics and recommendation depth
- Add structured export formats
- Add more automated test coverage for score and risk scenarios
