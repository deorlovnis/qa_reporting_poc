import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

from rag.data_loader import (
    load_jira_data,
    load_test_management_data,
    load_zendesk_data,
)

# Load environment variables from .env file
load_dotenv()

# Ensure the GOOGLE_API_KEY is set
if os.getenv("GOOGLE_API_KEY") is None:
    raise ValueError("GOOGLE_API_KEY environment variable not set.")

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

def create_and_populate_database():
    """
    Loads data from all sources, embeds it, and stores it in a persistent Chroma database
    with separate collections for each data source.
    """
    # Load the documents
    zendesk_docs = load_zendesk_data()
    jira_docs = load_jira_data()
    zephyr_docs = load_test_management_data()

    # Create the Chroma database with a separate collection for each data source
    Chroma.from_documents(
        documents=zendesk_docs,
        embedding=embedding_model,
        collection_name="zendesk",
        persist_directory=DB_DIR,
    )
    Chroma.from_documents(
        documents=jira_docs,
        embedding=embedding_model,
        collection_name="jira",
        persist_directory=DB_DIR,
    )
    Chroma.from_documents(
        documents=zephyr_docs,
        embedding=embedding_model,
        collection_name="zephyr",
        persist_directory=DB_DIR,
    )
    print("Database created and populated successfully.")

if __name__ == "__main__":
    create_and_populate_database()
