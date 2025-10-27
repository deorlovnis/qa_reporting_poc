import json
import os
import pytest
from deepeval.metrics import ContextualPrecisionMetric, ContextualRecallMetric
from deepeval.test_case import LLMTestCase
from deepeval.models import GeminiModel
from dotenv import load_dotenv
from rag.rag_tools import search_zendesk_db, search_jira_db, search_zephyr_db

load_dotenv()

@pytest.fixture(scope="function")
def google_eval_model():
    return GeminiModel(
        model_name="gemini-2.5-pro",
        api_key=os.getenv("GOOGLE_API_KEY")
    )

def load_golden_test_set(file_path: str = "examples/golden/rag_golden.json"):
    """Loads the golden test set for RAG validation."""
    with open(file_path, 'r') as f:
        return json.load(f)

test_cases = load_golden_test_set()

search_functions = {
    "zendesk": search_zendesk_db,
    "jira": search_jira_db,
    "zephyr": search_zephyr_db
}

@pytest.mark.parametrize("test_case", test_cases)
async def test_rag_retrieval(test_case, google_eval_model):
    search_function = search_functions.get(test_case["collection"])
    if not search_function:
        pytest.fail(f"Unknown source in test case: {test_case['collection']}")

    retrieved_documents = search_function.func(test_case["query"])
    actual_output = "\n".join([doc.page_content for doc in retrieved_documents])

    # Create the deepeval test case
    llm_test_case = LLMTestCase(
        input=test_case["query"],
        actual_output=actual_output,
        expected_output=test_case["expected_doc_id"], # Using doc_id for validation
        retrieval_context=[doc.page_content for doc in retrieved_documents]
    )

    precision_metric = ContextualPrecisionMetric(threshold=0.5, model=google_eval_model)
    recall_metric = ContextualRecallMetric(threshold=0.5, model=google_eval_model)

    await precision_metric.a_measure(llm_test_case)
    await recall_metric.a_measure(llm_test_case)

    assert precision_metric.is_successful(), f"Precision failed for query: {test_case['query']}"
    assert recall_metric.is_successful(), f"Recall failed for query: {test_case['query']}"
