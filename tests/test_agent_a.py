import pytest
import json
import os
from dotenv import load_dotenv
from analyst_agent.agent_a import run_analyst_agent
from deepeval.metrics import SummarizationMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase
from deepeval.models import GeminiModel

load_dotenv()

# 1. Reliability Test
def test_agent_a_reliability():
    """Tests if the agent returns a valid, non-empty JSON object."""
    query = "Summarize ticket trends for the last 30 days."
    result, _ = run_analyst_agent(query)
    
    assert isinstance(result, dict), "Agent should return a dictionary."
    assert "error" not in result, f"Agent returned an error: {result.get('error')}"
    assert "trendSummary" in result, "Key 'trendSummary' missing from agent output."

# 2. Accuracy Test
def load_golden_report():
    """Loads the golden report for accuracy testing."""
    with open("examples/golden/a_golden.json", "r") as f:
        return json.load(f)

@pytest.fixture(scope="module")
def google_eval_model():
    """Fixture for the deepeval model."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        pytest.fail("GOOGLE_API_KEY environment variable not set.")
    return GeminiModel(model_name="gemini-2.5-pro", api_key=api_key)

def test_agent_a_accuracy(google_eval_model):
    """Tests the agent's output against a golden report for accuracy."""
    golden_report = load_golden_report()
    
    # Construct a query from the golden report metadata
    start = golden_report["reportMetadata"]["timeframe"]["start"]
    end = golden_report["reportMetadata"]["timeframe"]["end"]
    query = f"Generate a QA trend report for the timeframe {start} to {end}."

    actual_report, retrieval_context = run_analyst_agent(query)
    actual_finding = actual_report["trendSummary"]["newlyDiscoveredTrends"][0]["finding"]
    expected_finding = golden_report["trendSummary"]["newlyDiscoveredTrends"][0]["finding"]

    # Create the deepeval test case
    test_case = LLMTestCase(
        input=query,
        actual_output=actual_finding,
        expected_output=expected_finding,
        context=retrieval_context
    )
    
    # Define metrics
    summarization_metric = SummarizationMetric(threshold=0.85, model=google_eval_model)
    faithfulness_metric = FaithfulnessMetric(threshold=0.90, model=google_eval_model)

    # Assert metric success
    assert summarization_metric.measure(test_case), "Summarization metric failed."
    assert faithfulness_metric.measure(test_case), "Faithfulness metric failed."

    # Also, verify a classification field directly
    actual_severity = actual_report["trendSummary"]["newlyDiscoveredTrends"][0]["severity"]
    expected_severity = golden_report["trendSummary"]["newlyDiscoveredTrends"][0]["severity"]
    assert actual_severity == expected_severity, (
        f"Severity classification mismatch. "
        f"Expected: {expected_severity}, Got: {actual_severity}"
    )
