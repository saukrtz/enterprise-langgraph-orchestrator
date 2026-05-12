from langgraph.graph import StateGraph, END
from state.state import WorkflowState
from agents.supervisor import supervisor_agent
from agents.validation import validation_agent
from agents.remediation import remediation_agent
from agents.optimization import optimization_agent
from agents.governance import governance_agent

def validation_router(state: WorkflowState):
    """
    Routes to remediation if validation fails, otherwise proceeds to optimization.
    """
    if state.get("remediation_required", False):
        return "remediation"
    return "optimization"

# Initialize the graph
workflow = StateGraph(WorkflowState)

# Add nodes
workflow.add_node("supervisor", supervisor_agent)
workflow.add_node("validation", validation_agent)
workflow.add_node("remediation", remediation_agent)
workflow.add_node("optimization", optimization_agent)
workflow.add_node("governance", governance_agent)

# Set entry point
workflow.set_entry_point("supervisor")

# Define edges
workflow.add_edge("supervisor", "validation")

# Conditional edge from validation
workflow.add_conditional_edges(
    "validation",
    validation_router,
    {
        "remediation": "remediation",
        "optimization": "optimization"
    }
)

# After remediation, go to optimization
workflow.add_edge("remediation", "optimization")

# Sequential flow for the rest
workflow.add_edge("optimization", "governance")
workflow.add_edge("governance", END)

# Compile the graph
app = workflow.compile()
