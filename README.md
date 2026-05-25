# OpenTech AI Policy & Compliance Assistant

## Overview
This project is an **AI-powered Compliance Assistant**. It uses a Multi-Agent architecture and RAG (Retrieval-Augmented Generation) to evaluate complex employee scenarios against a real Corporate Handbook. 

It acts as an automated HR & Compliance Officer that reads a case, retrieves the relevant policy, evaluates the risk, and outputs a structured decision.

## Architecture & Workflow
1. **Document Ingestion:** The `handbook.md` is loaded, chunked, and embedded into a local ChromaDB vector store using Gemini Embeddings.
2. **Retrieval Agent:** When a scenario is submitted, the system queries the vector store for the most relevant policy clauses.
3. **Evaluation Agent:** A strict compliance prompt is passed to the Gemini 1.5 Flash LLM, injecting the retrieved context and the user's scenario.
4. **Summary Agent:** The LLM forces a structured JSON output, extracting the Status (Compliant/Non-Compliant), Risk Level, Reasoning, and Exact Citations.

## Setup Instructions

1. **Clone/Open the repository** and navigate to this folder.
2. **Set up your API Key:**
   - Open the `.env` file.
   - Replace `your_gemini_api_key_here` with your actual Google Gemini API Key.
3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Initialize the Vector Database:**
   Run the RAG engine once to ingest the handbook into ChromaDB.
   ```bash
   python rag_engine.py
   ```
5. **Start the Backend API:**
   ```bash
   python app.py
   ```
   *The FastAPI server will run on http://localhost:8000*
6. **Start the Frontend UI:**
   Open a new terminal window in this folder and run:
   ```bash
   streamlit run frontend.py
   ```
   *The Streamlit dashboard will open in your browser.*

## Limitations & Future Scope
- **Current Limitation:** The system uses a relatively small, mock handbook. A real-world deployment would require chunking hundreds of PDF pages, which might require more advanced hybrid search (BM25 + Vector) to maintain accuracy.
- **Future Scope:** Adding a "Human Override" audit log database, allowing HR Managers to click "Approve" or "Reject" on the AI's recommendation and saving that data to fine-tune future models.
