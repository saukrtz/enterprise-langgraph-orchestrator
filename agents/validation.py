from langchain_groq import ChatGroq
from state.state import WorkflowState
import os

def validation_agent(state: WorkflowState):
    print("\n[Quality] Running Validation Agent...")
    
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    
    # Simulating a schema check - In a real scenario, we'd pass actual metadata here.
    prompt = "Validate this data engineering schema: {ID: Int, Name: String, Salary: Float}. Return 'PASSED' if correct or 'FAILED' with reason."
    response = llm.invoke(prompt)
    
    status = response.content.strip()
    state["validation_status"] = status
    state["messages"].append(f"Validation: {status}")
    
    # Set remediation flag if failed
    state["remediation_required"] = "FAILED" in status.upper()
    
    return state
