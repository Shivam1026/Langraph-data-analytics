from typing import TypedDict, List, Dict, Any, Optional

class MultiAgentState(TypedDict):
    # Input data
    query: str
    df_metadata: Optional[Dict[str, Any]]
    
    # Internal routing and results
    current_agent: str
    column_descriptions: Dict[str, str]
    analysis_results: List[str]
    visualization_code: Optional[str]
    visualization_path: Optional[str]
    
    # Final response
    final_output: str
    steps: List[str]
