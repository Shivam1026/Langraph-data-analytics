import json
import re
from graph.state import MultiAgentState
from model.inference import inference_engine

def column_describer_agent(state: MultiAgentState):
    """Analyze columns and provide natural language descriptions with robust fallback."""
    metadata = state['df_metadata']
    if not metadata:
        return state
    
    print("[TERMINAL] Entering Column Describer Agent...")
    
    prompt = f"""Task: Describe the following data columns based on their names and types.
Columns: {metadata['columns']}
Types: {metadata['dtypes']}

Respond ONLY with a JSON object where keys are column names and values are short descriptions.
Example: {{"price": "The cost of the item in dollars"}}
JSON:"""
    
    response = inference_engine.generate(prompt, max_length=300)
    print(f"[TERMINAL] Describer model response received. Length: {len(response)}")
    
    try:
        # Keep regex extraction for observability and handling potential model chatter
        match = re.search(r'\{.*\}', response, re.DOTALL)
        if match:
            json_str = match.group()
            descriptions = json.loads(json_str)
            print("[TERMINAL] Successfully parsed descriptions JSON.")
            # Ensure all columns are present in the output
            final_descriptions = {col: descriptions.get(col, f"Column containing {metadata['dtypes'].get(col, 'data')}") for col in metadata['columns']}
            state['column_descriptions'] = final_descriptions
        else:
            raise ValueError("No JSON object found in response")
    except Exception as e:
        # Robust fallback preserved as requested
        print(f"[TERMINAL] Describer failed to parse JSON: {e}. Using fallback descriptions.")
        state['column_descriptions'] = {col: f"A column representing {col.replace('_', ' ').lower()} (Type: {metadata['dtypes'].get(col, 'data')})" for col in metadata['columns']}
        state['steps'].append(f"describer_fallback_used: {str(e)}")
        
    state['steps'].append("column_describer")
    return state
