from langgraph.graph import StateGraph, END
from graph.state import MultiAgentState
from graph.agents.describer import column_describer_agent
from graph.agents.analyst import data_analyst_agent
from graph.agents.visualizer import visualization_agent

def orchestrator(state: MultiAgentState):
    """Summarize all agent findings."""
    analysis = "\n".join(state['analysis_results'])
    descriptions = str(state['column_descriptions'])
    
    state['final_output'] = f"Data Descriptions: {descriptions}\nAnalysis Insights: {analysis}"
    state['steps'].append("orchestrator")
    return state

# Define the graph
builder = StateGraph(MultiAgentState)

builder.add_node("describer", column_describer_agent)
builder.add_node("analyst", data_analyst_agent)
builder.add_node("visualizer", visualization_agent)
builder.add_node("orchestrator", orchestrator)

# Define transitions
builder.set_entry_point("describer")
builder.add_edge("describer", "analyst")
builder.add_edge("analyst", "visualizer")
builder.add_edge("visualizer", "orchestrator")
builder.add_edge("orchestrator", END)

# Compile the graph
multi_agent_workflow = builder.compile()
