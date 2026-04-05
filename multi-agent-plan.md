# Updated Development Plan: Multi-Agent Data Analyst AI (Streamlit + FastAPI + LangGraph)

## Objective
Build a multi-agent system that allows users to upload CSV/Excel files, automatically describe columns, and perform data analysis/visualization using LangGraph agents.

## New System Architecture
1. **Frontend (Streamlit UI)**: File upload, data display, and chat interface.
2. **Preprocessing Layer (Pandas)**: Handles data cleaning, basic statistics, and metadata extraction.
3. **Backend (FastAPI - Optional)**: Acts as an API gateway for the multi-agent system.
4. **Multi-Agent System (LangGraph)**:
   - **Column Description Agent**: Analyzes data types and provides natural language descriptions of each column.
   - **Data Analyst Agent**: Performs complex analysis (e.g., correlations, grouping) based on user queries.
   - **Visualization Agent**: Generates plots and returns base64 images or Plotly charts.

## Updated Project Structure
```text
C:\Users\DELL\Desktop\Langraph\
├── app/
│   ├── main.py          # FastAPI API Gateway (optional)
│   └── ui.py            # Streamlit UI Layer
├── graph/
│   ├── __init__.py
│   ├── state.py         # Updated Multi-Agent State (includes DF metadata)
│   ├── workflow.py      # Main Graph Orchestrator
│   └── agents/
│       ├── __init__.py
│       ├── describer.py # Column Description Agent
│       ├── analyst.py   # Data Analyst Agent
│       └── visualizer.py# Visualization Agent
├── model/
│   └── inference.py     # HF Model for reasoning
├── preprocessing/
│   └── processor.py     # Pandas data handling
├── config/
│   └── settings.py
├── .env
├── requirements.txt
└── README.md
```

## Implementation Phases

### Phase 1: Environment Update
1. Update `requirements.txt` to include `streamlit`, `pandas`, `openpyxl`, `matplotlib`, `seaborn`, `plotly`.
2. Install new dependencies in the venv.

### Phase 2: Preprocessing & Metadata
1. Implement `preprocessing/processor.py` to:
   - Load CSV/Excel using Pandas.
   - Extract schema (column names, types, first few rows).
   - Generate basic summary statistics.

### Phase 3: Multi-Agent LangGraph Layer
1. **State Definition (`graph/state.py`)**:
   - `df_metadata`: Column names, types, summary.
   - `analysis_results`: Output from agents.
   - `visualization_path`: Path or base64 of generated charts.
2. **Agent Nodes (`graph/agents/`)**:
   - `describer`: Uses the LLM to explain what each column means based on metadata.
   - `analyst`: Performs specific logic or uses LLM to suggest analysis steps.
   - `visualizer`: Generates Python code for plots and executes it safely.
3. **Workflow Orchestration**: Define conditional edges (e.g., if a user asks for a chart, route to `visualizer`).

### Phase 4: Streamlit UI
1. Implement `app/ui.py`:
   - `st.file_uploader` for data files.
   - Display a preview of the data (`st.dataframe`).
   - Integration with the LangGraph workflow.
   - Display chat responses and rendered visualizations.

### Phase 5: Testing & Integration
1. Verify end-to-end flow: File Upload -> Description -> Query -> Result + Visualization.

## Verification Steps
- [ ] CSV/Excel files load and display correctly in Streamlit.
- [ ] Column Description Agent identifies column roles (e.g., "ID", "Date", "Sales").
- [ ] Data Analyst Agent provides relevant insights.
- [ ] Visualization Agent generates and displays charts in the UI.
- [ ] All API keys and secrets remain secured in `.env`.
