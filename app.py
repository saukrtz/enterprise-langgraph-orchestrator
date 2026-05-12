import os
from graph.workflow import app

def run_pipeline():
    print("="*60)
    print("ENTERPRISE MULTI-AGENT DATA PIPELINE")
    print("="*60)
    
    # Initial state
    initial_state = {
        "messages": [],
        "validation_status": "",
        "optimization_status": "",
        "governance_status": "",
        "remediation_required": False,
        "final_report": ""
    }
    
    # Invoke the workflow
    result = app.invoke(initial_state)
    
    print("\n" + "="*60)
    print("FINAL ENTERPRISE REPORT")
    print("="*60)
    print(result["final_report"])
    print("="*60)
    print("\nWorkflow Execution Log Summary:")
    for msg in result["messages"]:
        print(f"- {msg[:100]}...")

if __name__ == "__main__":
    run_pipeline()
