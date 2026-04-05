from graph.state import MultiAgentState
from model.inference import inference_engine

def data_analyst_agent(state: MultiAgentState):
    """Perform data analysis based on user query and metadata."""
    query = state['query']
    metadata = state['df_metadata']
    descriptions = state['column_descriptions']
    
    print("[TERMINAL] Entering Data Analyst Agent...")
    
    prompt = f"""
    You are a Data Analyst. User Query: {query}
    Dataset Metadata: {metadata}
    Column Meanings: {descriptions}
    
    Analyze the data and provide insights or specific findings.
    """
    
    response = inference_engine.generate(prompt)
    print(f"[TERMINAL] Analyst response received. Summary: {response[:50]}...")
    state['analysis_results'].append(response)
    state['steps'].append("data_analyst")
    return state
