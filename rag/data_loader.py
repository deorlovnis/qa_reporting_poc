import json
from typing import List, Dict, Any
from langchain_core.documents import Document

def _format_metadata(metadata: Dict[str, Any]) -> Dict[str, Any]:
    """Converts list values in metadata to comma-separated strings and removes None values."""
    formatted = {}
    for key, value in metadata.items():
        if value is None:
            continue
        if isinstance(value, list):
            formatted[key] = ", ".join(map(str, value))
        else:
            formatted[key] = value
    return formatted

def load_json_file(file_path: str) -> List[Dict[str, Any]]:
    """Loads a JSON file and returns its content."""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return []
    except json.JSONDecodeError:
        print(f"Error: The file at {file_path} is not a valid JSON file.")
        return []

def create_documents_from_data(data: List[Dict[str, Any]], content_fields: List[str], metadata_fields: List[str]) -> List[Document]:
    """Creates a list of LangChain Documents from a list of dictionaries."""
    documents = []
    for item in data:
        page_content = "\n".join([str(item.get(field, '')) for field in content_fields])
        metadata = {field: item.get(field) for field in metadata_fields}
        formatted_metadata = _format_metadata(metadata)
        documents.append(Document(page_content=page_content, metadata=formatted_metadata))
    return documents

def load_zendesk_data(file_path: str = "examples/zendesk_data.json") -> List[Document]:
    """Loads Zendesk data and transforms it into a list of Documents."""
    data = load_json_file(file_path)
    content_fields = ['description', 'comments']
    metadata_fields = ['id', 'status', 'tags']
    return create_documents_from_data(data, content_fields, metadata_fields)

def load_jira_data(file_path: str = "examples/jira_data.json") -> List[Document]:
    """Loads Jira data and transforms it into a list of Documents."""
    data = load_json_file(file_path)
    content_fields = ['summary', 'description']
    metadata_fields = ['id', 'status', 'labels']
    return create_documents_from_data(data, content_fields, metadata_fields)

def load_test_management_data(file_path: str = "examples/zephyr_data.json") -> List[Document]:
    """Loads test management data and transforms it into a list of Documents."""
    data = load_json_file(file_path)
    content_fields = ['summary', 'description', 'steps', 'expected_result']
    metadata_fields = ['id', 'status', 'priority']
    return create_documents_from_data(data, content_fields, metadata_fields)
