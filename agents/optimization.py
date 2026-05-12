from langchain_groq import ChatGroq
from state.state import WorkflowState

def optimization_agent(state: WorkflowState):
    print("\n[Efficiency] Running Optimization Agent...")
    
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)
    prompt = "Suggest a storage optimization strategy (Partitioning/Compression) for a large sales dataset in Snowflake."
    response = llm.invoke(prompt)
    
    state["optimization_status"] = response.content
    state["messages"].append("Optimization: Strategy generated.")
    return state
