# QA Reporting AI Assistant (PoC)

This project is a quick proof-of-concept to explore the feasibility of an AI agent for QA monthly reporting. The focus is on automating the tedious analysis of Zendesk tickets and mapping them to Jira and Zephyr. A key part of this experiment is using the `deepeval` library to evaluate the agent's performance. The included examples try to anticipate what the unstructured data might look like, and the "golden" data represents the ideal expected answer. 

## Getting Started

Follow these steps to get the project up and running on your local machine.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/qa_reporting_poc.git
    cd qa_reporting_poc
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```
    On Windows, use `venv\Scripts\activate`.

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Configuration

1.  Create a `.env` file in the root of the project by copying the example file:
    ```bash
    cp .example.env .env
    ```

2.  Open the `.env` file and add your Google API key:
    ```env
    GOOGLE_API_KEY="your_google_api_key_here"
    ```

Now you are ready to run the agents.
