class RepoReporter:

    def create_report( self, repo_data, scores, risks, advice ):
        report = []

        report.append("====================")
        report.append("GITSIGNAL REPORT")
        report.append("====================")
        report.append("")
        report.append(f"Repository: {repo_data['name']}")
        report.append(f"URL: {repo_data['url']}")
        report.append(f"Stars: {repo_data['stars']}")
        report.append(f"Issues: {repo_data['open_issues']}")
        report.append("")
        report.append("SCORES")
        report.append("--------------------")
        report.append(f"Health Score: {scores['health_score']}")
        report.append(f"Documentation Score: {scores['documentation_score']}")
        report.append(f"Contributor Score: {scores['contributor_score']}")
        report.append(f"Overall Score: {scores['overall_score']}")
        report.append("")
        report.append("RISKS")
        report.append("--------------------")

        for risk in risks:
            report.append(f"- {risk}")

        report.append("")
        report.append("RECOMMENDATIONS")
        report.append("-----------------------") 

        for recommendation in advice:
            report.append(f"- {recommendation}")

        return "\n".join(report)
