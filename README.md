## 📊 LangGraph Multi-Agent Data Analytics AI
An intelligent data analytics platform using LangGraph, FastAPI, and Streamlit to analyze, describe, and visualize CSV/Excel datasets using GPT-4o-mini. [1, 2, 3] 
------------------------------
## 🚀 Features

* 📂 Multi-Format Upload: Supports CSV and Excel (.xls, .xlsx) files.
* 📑 Flexible Data Preview: Paginated data tables (10, 50, 75, 100 rows).
* 🤖 Orchestrated Multi-Agent Architecture:
* Column Describer Agent: Automatically maps and explains database schema.
   * Data Analyst Agent: Extracts deep data insights via natural language.
   * Visualization Agent: Generates and executes isolated chart-generation Python code.
* 💬 Chat Interface: Query data using plain conversational English.
* 📈 Dynamic Charts: Renders distribution plots, bar charts, and line graphs instantly.
* 🖥️ Terminal Observability: Prints detailed backend execution logs in real-time. [4, 5, 6, 7, 8] 

------------------------------
## 🛠️ Tech Stack

* Frontend: Streamlit
* Orchestration: LangGraph
* API Layer: FastAPI
* Data Processing: Pandas
* Graphics: Matplotlib, Seaborn
* Core LLM: OpenAI GPT-4o-mini [9] 

------------------------------
## 🚦 Getting Started## 1. Prerequisites

* Python 3.10 or higher
* OpenAI API Key [10] 

## 2. Installation

# Clone the repository
git clone https://github.com/Shivam1026/Langraph-data-analytics.git
cd Langraph-data-analytics
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
# Install dependencies
pip install -r requirements.txt

## 3. Configuration
Create a .env file in the root directory: [11] 

OPENAI_API_KEY=your_openai_api_key_here

## 4. Running the Application

streamlit run app.py

------------------------------
## 📸 Usage Workflow

   1. Upload: Drop a CSV or Excel file into the sidebar uploader.
   2. Explore: Inspect the data structure using interactive pagination filters.
   3. Analyze: Type a request like "Show me the correlation between sales and profit" to trigger the multi-agent workflow. [12] 

------------------------------
Would you like me to add sections for API Documentation, Architecture Diagrams, or specific Contribution Guidelines?

[1] [https://blog.devgenius.io](https://blog.devgenius.io/empowering-conversations-with-your-data-langgraph-rag-and-openai-leveraging-bigquery-ee034bcb8916)
[2] [https://ai-analytics.wharton.upenn.edu](https://ai-analytics.wharton.upenn.edu/uncategorized/exploring-data-with-chatgpt-a-step-by-step-guide/)
[3] [https://www.financealliance.io](https://www.financealliance.io/gpt-4o-mini-in-excel-google-sheets/)
[4] [https://www.theunwindai.com](https://www.theunwindai.com/p/build-an-ai-data-analysis-agent)
[5] [https://pub.towardsai.net](https://pub.towardsai.net/agentic-ai-project-build-multi-agent-text2sql-chatbot-for-ecommerce-database-c8d0e294ec94)
[6] [https://medium.com](https://medium.com/@claudiofilho22/creating-a-sql-bi-agent-using-langgraph-vertex-ai-agent-builder-9c497d38de53)
[7] [https://developer.nvidia.com](https://developer.nvidia.com/blog/building-an-interactive-ai-agent-for-lightning-fast-machine-learning-tasks/)
[8] [https://medium.com](https://medium.com/aimonks/building-ai-driven-text-to-sql-systems-a-production-grade-rag-architecture-for-intelligent-1c4109875a1e)
[9] [https://arxiv.org](https://arxiv.org/html/2502.01549v1)
[10] [https://github.com](https://github.com/brevia-ai/brevia)
[11] [https://github.com](https://github.com/xJQx/study-gpt)
[12] [https://github.com](https://github.com/maitreyaz/DataSloth-Data-Analysis-AI-Agent)
