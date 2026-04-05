import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import textwrap
from preprocessing.processor import data_processor
from graph.workflow import multi_agent_workflow
from model.inference import inference_engine

st.set_page_config(page_title="Multi-Agent AI Data Analyst", layout="wide")

st.title("📊 Multi-Agent AI Data Analyst")
st.markdown("Upload a CSV or Excel file and let our AI agents analyze it for you.")

# File Uploader
uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx", "xls"])

if uploaded_file:
    # Save file temporarily
    file_path = f"temp_{uploaded_file.name}"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Preprocessing
    df = data_processor.load_data(file_path)
    metadata = data_processor.get_metadata(df)
    
    st.subheader("Data Preview")
    
    # Pagination settings
    rows_per_page = st.selectbox("Rows per page", options=[10, 50, 75, 100], index=0)
    total_rows = len(df)
    total_pages = (total_rows // rows_per_page) + (1 if total_rows % rows_per_page > 0 else 0)
    
    if total_pages > 1:
        page_number = st.number_input(f"Page (1-{total_pages})", min_value=1, max_value=total_pages, value=1)
    else:
        page_number = 1
        
    start_idx = (page_number - 1) * rows_per_page
    end_idx = min(start_idx + rows_per_page, total_rows)
    
    st.dataframe(df.iloc[start_idx:end_idx], use_container_width=True)
    st.caption(f"Showing {start_idx + 1} to {end_idx} of {total_rows} records")
    
    st.subheader("Data Insights & Chat")
    user_query = st.text_input("Ask a question about your data (e.g., 'What is the total sales by region?' or 'Plot the distribution of prices')")
    
    if st.button("Analyze"):
        print(f"\n[TERMINAL] Starting analysis for query: '{user_query}'")
        with st.spinner("AI Agents are working..."):
            # Initialize Multi-Agent State
            initial_state = {
                "query": user_query,
                "df_metadata": metadata,
                "current_agent": "describer",
                "column_descriptions": {},
                "analysis_results": [],
                "visualization_code": None,
                "visualization_path": None,
                "final_output": "",
                "steps": []
            }
            
            # Invoke Workflow
            print("[TERMINAL] Invoking LangGraph Multi-Agent Workflow...")
            result = multi_agent_workflow.invoke(initial_state)
            print(f"[TERMINAL] Workflow complete. Steps taken: {' -> '.join(result['steps'])}")
            
            # Display Column Descriptions
            with st.expander("Column Descriptions"):
                st.write(result['column_descriptions'])
            
            # Display Analysis Results
            st.markdown("### 🤖 Analysis Output")
            st.write(result['final_output'])
            
            # Display Visualization if generated
            if result['visualization_code'] and len(result['visualization_code']) > 10:
                st.markdown("### 📈 Visualization")
                
                # Execute the generated code with df in context
                try:
                    # Clear previous plots
                    plt.clf()
                    plt.close('all')
                    
                    # Dedent and clean the code
                    clean_code = textwrap.dedent(result['visualization_code']).strip()
                    
                    # Basic check to see if it actually looks like code
                    if any(kw in clean_code for kw in ["plt.", "sns.", "import ", "df"]):
                        # Ensure savefig is present
                        if "plt.savefig" not in clean_code:
                            clean_code += "\nplt.savefig('chart.png')"
                        
                        # Run the code!
                        exec_globals = {"df": df, "plt": plt, "sns": sns, "pd": pd}
                        exec(clean_code, exec_globals)
                        
                        # Show the saved image
                        if os.path.exists("chart.png"):
                            st.image("chart.png", use_container_width=True)
                            st.success("Chart generated successfully!")
                            # Close the plot to free memory
                            plt.close()
                        else:
                            st.warning("Code executed but no 'chart.png' was saved.")
                            st.code(clean_code, language='python')
                    else:
                        st.warning("The agent returned conversational text instead of executable code.")
                        st.info(f"Model Response: {clean_code[:300]}...")
                except Exception as e:
                    st.error(f"Visualization Execution Error: {e}")
                    st.markdown("**Generated Code that failed:**")
                    st.code(result['visualization_code'], language='python')
            
            st.info(f"Execution Steps: {' -> '.join(result['steps'])}")

    # Clean up
    if os.path.exists(file_path):
        os.remove(file_path)
else:
    st.info("Please upload a file to begin.")
