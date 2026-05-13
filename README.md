## 📊 LangGraph Multi-Agent Data Analytics AI
## An intelligent data analytics platform using LangGraph, FastAPI, and Streamlit to analyze, describe, and visualize CSV/Excel datasets using GPT-4o-mini. 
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
* 🖥️ Terminal Observability: Prints detailed backend execution logs in real-time. 

------------------------------
## 🛠️ Tech Stack

* Frontend: Streamlit
* Orchestration: LangGraph
* API Layer: FastAPI
* Data Processing: Pandas
* Graphics: Matplotlib, Seaborn
* Core LLM: OpenAI GPT-4o-mini 

------------------------------
## 🚦 Getting Started## 1. Prerequisites

* Python 3.10 or higher
* OpenAI API Key 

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
Create a .env file in the root directory: 

OPENAI_API_KEY=your_openai_api_key_here

## 4. Running the Application

streamlit run app.py

------------------------------
## 📸 Usage Workflow

   1. Upload: Drop a CSV or Excel file into the sidebar uploader.
   2. Explore: Inspect the data structure using interactive pagination filters.
   3. Analyze: Type a request like "Show me the correlation between sales and profit" to trigger the multi-agent workflow. 
------------------------------

