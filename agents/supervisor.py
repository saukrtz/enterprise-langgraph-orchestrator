import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from state.state import WorkflowState

load_dotenv()

def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.1
    )

def supervisor_agent(state: WorkflowState):
    print("\n[Brain] Running Supervisor Agent...")
    
    llm = get_llm()
    prompt = "You are an Enterprise Workflow Supervisor. Initiate the data engineering quality pipeline. Provide a brief startup message."
    response = llm.invoke(prompt)
    
    state["messages"].append(f"Supervisor: {response.content}")
    return state
