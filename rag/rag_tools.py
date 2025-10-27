from langchain.tools import tool
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from typing import List
from dotenv import load_dotenv

load_dotenv()

# Initialize the embedding model
embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    task_type="retrieval_document",
    google_api_key=None,
    client_options=None,
    transport=None,
    request_options=None,
)

# Define the persistent directory for the Chroma database
DB_DIR = "./db"

def _create_retriever(collection_name: str, k: int = 5):
    """Creates a retriever for a specific collection in the Chroma database."""
    vector_store = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embedding_model,
        collection_name=collection_name,
    )
    return vector_store.as_retriever(search_kwargs={"k": k})

@tool
def search_zendesk_db(query: str) -> List[Document]:
    """Searches the Zendesk knowledge base for relevant documents."""
    retriever = _create_retriever("zendesk")
    return retriever.invoke(query)

@tool
def search_jira_db(query: str) -> List[Document]:
    """Searches the Jira knowledge base for relevant documents."""
    retriever = _create_retriever("jira")
    return retriever.invoke(query)

@tool
def search_zephyr_db(query: str) -> List[Document]:
    """Searches the Zephyr (test management) knowledge base for relevant documents."""
    retriever = _create_retriever("zephyr")
    return retriever.invoke(query)
