🚀 AI Data Analyst

Natural Language → SQL → Insights

This project is an AI-powered data analytics app that lets users query a database using plain English.
Powered by DeepSeek R1 (via Ollama) and built with Streamlit, the app automatically converts natural-language questions into SQL, executes them on a SQLite database, and returns structured results instantly.

🌟 Features
✅ 1. Fully Functional Amazon-Style Dataset

The project auto-creates a real database with tables:

customers

products

orders

order_items

(Dummy data included)

✅ 2. Automatic Schema Extraction

Uses SQLAlchemy to read all tables + columns and create a schema map dynamically.

✅ 3. Natural-Language to SQL Conversion

Uses:

DeepSeek R1 (8B)

Served through Ollama

Prompted via LangChain

The model generates clean, executable SQL based on the user’s question.

✅ 4. Query Execution + Results

The generated SQL is executed on a live SQLite database and returns:

Tables

Lists

Aggregations

Joins
…depending on the user’s question.

✅ 5. Streamlit Frontend

A clean and modern UI:

Text box for user query

Spinner during LLM processing

Human-readable results

Responsive layout

🧠 Architecture
User Prompt → LLM (DeepSeek via Ollama)
                    ↓
               SQL Query
                    ↓
           SQLite Database
                    ↓
              Query Result
                    ↓
               Streamlit UI

🧩 Tech Stack
Backend

Python

SQLite

SQLAlchemy

AI Layer

DeepSeek R1 (8B)

Ollama

LangChain

Frontend

Streamlit

📦 Installation
1️⃣ Clone the Repository
git clone https://github.com/your-repo/ai-data-analyst.git
cd ai-data-analyst

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Install & Run Ollama

Download Ollama from:
https://ollama.com

Pull the model:

ollama pull deepseek-r1:8b

4️⃣ Run Streamlit App
streamlit run app.py

🗄️ Database Setup

The project automatically:

Creates amazon.db

Creates required tables

Inserts dummy data

If needed, delete amazon.db to recreate clean data.

📁 Project Structure
📦 ai-data-analyst
├── app.py                    # Streamlit UI
├── main.py                   # SQL generation + database logic
├── amazon.db                 # Auto-generated SQLite database
├── requirements.txt
└── README.md
