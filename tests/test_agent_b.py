import json
import pytest
from mapper_agent.agent_b import run_mapper_agent
from typing import Dict, Any

def load_json_file(path: str) -> Dict[str, Any]:
    """Helper function to load a JSON file."""
    with open(path, "r") as f:
        return json.load(f)

def test_agent_b_reliability():
    """
    Tests if Agent B returns a valid, non-empty JSON object with the correct structure.
    """
    agent_a_golden_output = load_json_file("examples/golden/a_golden.json")
    actual_report = run_mapper_agent(agent_a_golden_output)

    assert isinstance(actual_report, dict)
    assert "reportMetadata" in actual_report
    assert "dashboardData" in actual_report
    assert "findings" in actual_report
    assert len(actual_report["findings"]) > 0

def test_agent_b_mapping_accuracy():
    """
    Tests if Agent B can accurately map findings to the correct Jira and Zephyr tickets
    by comparing its output against a golden file.
    """
    # Load the input for Agent B (which is the output of Agent A)
    agent_a_golden_output = load_json_file("examples/golden/a_golden.json")
    
    # Load the expected final report (the "golden" output for Agent B)
    b_golden = load_json_file("examples/golden/b_golden.json")

    # Run Agent B
    actual_report = run_mapper_agent(agent_a_golden_output)

    # A direct comparison is a strong assertion for this deterministic agent.
    assert actual_report == b_golden, "The mapped report does not match the golden file."

