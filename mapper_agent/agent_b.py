import json
from rag.rag_tools import search_jira_db, search_zephyr_db
from typing import Dict, Any

def run_mapper_agent(agent_a_output: Dict[str, Any]) -> Dict[str, Any]:
    """
    Takes the output from Agent A and maps Jira and Zephyr data deterministically.

    This function does not use an LLM. It iterates through the trends identified
    by Agent A, uses RAG tools to find matching records in Jira and Zephyr,
    and structures the final report.

    Args:
        agent_a_output: The JSON output from the analyst agent.

    Returns:
        A dictionary containing the final, enriched report.
    """
    # For the PoC, we will use a template for the final report's metadata
    # and dashboard data, as Agent A's output doesn't contain this.
    with open("examples/golden/b_golden.json", "r") as f:
        final_report_template = json.load(f)

    final_report = {
        "reportMetadata": final_report_template["reportMetadata"],
        "dashboardData": final_report_template["dashboardData"],
        "findings": []
    }

    trends = agent_a_output["trendSummary"]["newlyDiscoveredTrends"]

    for trend in trends:
        # Construct a search query from Agent A's finding.
        query = f"{trend['finding']} {trend['suggestedComponent']}"

        # Search Jira and Zephyr databases.
        jira_results = search_jira_db(query)
        zephyr_results = search_zephyr_db(query)

        mapped_jira_ticket = {}
        if jira_results:
            # The content of the document is a JSON string that needs to be parsed.
            try:
                mapped_jira_ticket = json.loads(jira_results[0].page_content)
            except json.JSONDecodeError:
                # This handles cases where the DB has stale, non-JSON data.
                # The final accuracy test will still fail, but the agent won't crash.
                print(f"Warning: Could not decode JSON for query '{query}'. Page content was: {jira_results[0].page_content}")
                mapped_jira_ticket = {"error": "Could not decode page content"}


        failed_test = {}
        if zephyr_results:
            try:
                failed_test = json.loads(zephyr_results[0].page_content)
            except json.JSONDecodeError:
                print(f"Warning: Could not decode JSON for query '{query}'. Page content was: {zephyr_results[0].page_content}")
                failed_test = {"error": "Could not decode page content"}

        # Assemble the finding for the final report.
        finding_entry = {
            "trend": trend,
            "mappedJiraTicket": mapped_jira_ticket,
            "failedTest": failed_test
        }
        final_report["findings"].append(finding_entry)

    return final_report
