from langchain_groq import ChatGroq
from state.state import WorkflowState

def governance_agent(state: WorkflowState):
    print("\n[Compliance] Running Governance Agent...")
    
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.1)
    prompt = f"Review the following pipeline status and generate a final Enterprise Compliance Report:\nValidation: {state['validation_status']}\nOptimization: {state['optimization_status']}"
    response = llm.invoke(prompt)
    
    state["governance_status"] = "Compliance Passed"
    state["final_report"] = response.content
    state["messages"].append("Governance: Report finalized.")
    return state
