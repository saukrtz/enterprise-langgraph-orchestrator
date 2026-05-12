from typing import TypedDict, List, Optional

class WorkflowState(TypedDict):
    """
    Represents the shared state of the multi-agent workflow.
    """
    messages: List[str]
    validation_status: str
    optimization_status: str
    governance_status: str
    remediation_required: bool
    final_report: str
