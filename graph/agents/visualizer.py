from graph.state import MultiAgentState
from model.inference import inference_engine
import re

def visualization_agent(state: MultiAgentState):
    """Generate visualization code with high-precision extraction and cleaning."""
    query = state['query']
    metadata = state['df_metadata']
    
    # Check if visualization is needed
    if not any(word in query.lower() for word in ["plot", "chart", "graph", "distribution", "visualize", "show"]):
        print("[TERMINAL] No visualization keywords detected. Skipping Visualizer Agent.")
        return state

    print(f"[TERMINAL] Entering Visualization Agent for query: '{query}'")

    prompt = f"""Generate Python code to visualize data from a DataFrame named 'df'.
Columns: {metadata['columns']}
Query: {query}

Requirements:
1. Use matplotlib or seaborn.
2. Save the plot to 'chart.png' using plt.savefig('chart.png').
3. Output ONLY the Python code. 
4. DO NOT include markdown backticks like ```python.
5. DO NOT include any explanations or conversational text.
6. Start immediately with 'import matplotlib.pyplot as plt'.
"""
    
    response = inference_engine.generate(prompt, max_length=500)
    print(f"[TERMINAL] Visualization model raw response received. Length: {len(response)}")
    
    try:
        # 1. Strip markdown backticks if the model ignores instructions
        code = response.replace("```python", "").replace("```", "").strip()
        
        # 2. Find the first legitimate Python import or plotting command
        import_match = re.search(r"(import |from |plt\.|sns\.|df\[|df\.)", code)
        if import_match:
            code = code[import_match.start():].strip()
        
        # 3. Aggressive cleaning of trailing conversational text
        lines = code.split('\n')
        clean_lines = []
        for line in lines:
            stripped = line.strip()
            if stripped and (
                stripped.startswith(("import ", "from ", "plt.", "sns.", "df[", "df.", "fig", "ax", "plt.show", "plt.savefig", "#")) or
                ("=" in stripped and any(x in stripped for x in ["plt", "sns", "df", "pd"]))
            ):
                clean_lines.append(line)
        
        final_code = "\n".join(clean_lines)
        print(f"[TERMINAL] Cleaned visualization code snippet:\n{final_code[:150]}...")
        
        # 4. Final sanity check for common unterminated literals
        if final_code.count("'") % 2 != 0:
            final_code = final_code.rsplit("\n", 1)[0]
        if final_code.count('"') % 2 != 0:
            final_code = final_code.rsplit("\n", 1)[0]

        state['visualization_code'] = final_code
        state['visualization_path'] = "chart.png"
        state['steps'].append("visualization_code_extracted_v3")
    except Exception as e:
        print(f"[TERMINAL] Visualization extraction failed: {e}")
        state['steps'].append(f"visualization_extraction_failed: {str(e)}")
        
    return state
