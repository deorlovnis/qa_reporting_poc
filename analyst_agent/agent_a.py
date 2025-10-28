import json
from langchain import hub
from langchain.agents import AgentExecutor, create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from rag.rag_tools import search_zendesk_db
from langchain_core.prompts import PromptTemplate
from typing import List, Dict, Any, Tuple

def run_analyst_agent(query: str) -> Tuple[Dict[str, Any], List[str]]:
    """
    Initializes and runs the QA Analyst Agent (Agent A).
    
    Args:
        query: The user's request for the agent.

    Returns:
        A tuple containing:
        - A dictionary with the agent's structured JSON response.
        - A list of strings representing the retrieved context.
    """
    # Load the custom system prompt
    with open("analyst_agent/system_prompt.md", "r") as f:
        system_prompt_text = f.read()

    # Create a prompt template that incorporates the system prompt
    # This is a generic ReAct prompt structure
    template = system_prompt_text + """

Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}
"""
    prompt = PromptTemplate.from_template(template)
    
    # Initialize the LLM
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0)
    
    # Define the tools
    tools = [search_zendesk_db]
    
    # Create the agent
    agent = create_react_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True, 
        return_intermediate_steps=True,
        max_execution_time=120
    )
    
    # Invoke the agent and handle potential JSON errors
    try:
        raw_response = agent_executor.invoke({"input": query})
        json_response = json.loads(raw_response['output'])
        
        retrieval_context = []
        if 'intermediate_steps' in raw_response:
            for action, observation in raw_response['intermediate_steps']:
                if action.tool == 'search_zendesk_db':
                    # observation is a list of Document objects
                    retrieval_context.extend([doc.page_content for doc in observation])

        return json_response, retrieval_context
    except json.JSONDecodeError:
        # Simple retry logic can be added here
        print("Error: Agent did not return valid JSON.")
        return {"error": "Failed to decode JSON from agent response."}, []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return {"error": str(e)}, []
