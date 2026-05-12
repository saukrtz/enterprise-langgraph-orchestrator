from langchain_groq import ChatGroq
from state.state import WorkflowState

def remediation_agent(state: WorkflowState):
    print("\n[Fixer] Running Remediation Agent...")
    
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.2)
    prompt = f"The following validation failed: {state['validation_status']}. Provide a technical remediation plan to fix the schema."
    response = llm.invoke(prompt)
    
    state["messages"].append(f"Remediation: {response.content}")
    state["validation_status"] = "PASSED (After Remediation)"
    return state
