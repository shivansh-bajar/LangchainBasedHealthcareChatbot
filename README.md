# 🩺 Healthcare AI Chatbot (LLM + RAG)

An AI-powered chatbot for healthcare Q&A using **LLM (GPT-4)** and **RAG
(Retrieval-Augmented Generation)**.\
The system answers user health-related questions based on **verified
medical literature (e.g., WHO, PubMed PDFs)**, with safety guardrails to
prevent harmful or inaccurate responses.

------------------------------------------------------------------------

## 🚀 Features

-   **RAG Pipeline** with LangChain, OpenAI Embeddings, and Pinecone\
-   **Safety Guardrails** → avoids personal diagnoses & unsafe advice\
-   **FastAPI Backend** → handles query processing and model
    orchestration\
-   **React Frontend** → simple chat-style interface for users\
-   **PDF Ingestion** → upload medical documents, convert to embeddings,
    and index in Pinecone\
-   **Citations & Traceability** → answers are based on real documents

------------------------------------------------------------------------

## 📂 Project Structure

    healthcare-chatbot/
    ├── backend/
    │   ├── app.py               # FastAPI backend with GPT-4 + RAG
    │   ├── data_ingestion.py    # PDF ingestion & Pinecone indexing
    │   ├── requirements.txt     # Python dependencies
    ├── frontend/
    │   ├── src/
    │   │   ├── App.js           # Main React app
    │   │   └── Chat.js          # Chat UI component
    │   ├── package.json         # Frontend dependencies
    ├── documents/               # Place your PDFs here (e.g., WHO guidelines)
    ├── .env                     # API keys (not uploaded to GitHub!)
    └── README.md

------------------------------------------------------------------------

## 🔧 Setup Instructions

### 1. Clone the Repository

``` bash
git clone https://github.com/your-username/healthcare-chatbot.git
cd healthcare-chatbot
```

------------------------------------------------------------------------

### 2. Backend Setup (FastAPI)

#### Install dependencies

``` bash
cd backend
pip install -r requirements.txt
```

#### Add `.env` file

Create a file named **`.env`** in the project root:

    OPENAI_API_KEY=your_openai_api_key_here
    PINECONE_API_KEY=your_pinecone_api_key_here
    PINECONE_ENV=your_pinecone_environment_here

#### Ingest documents

Place medical PDFs in the `documents/` folder, then run:

``` bash
python data_ingestion.py
```

#### Run backend

``` bash
uvicorn app:app --reload
```

Backend runs at: <http://localhost:8000>

------------------------------------------------------------------------

### 3. Frontend Setup (React)

#### Install dependencies

``` bash
cd frontend
npm install
```

#### Start frontend

``` bash
npm start
```

Frontend runs at: <http://localhost:3000>

------------------------------------------------------------------------

## 🛡 Safety & Limitations

-   This chatbot **does not provide medical diagnoses**.\
-   Answers are limited to the ingested documents (e.g., WHO, PubMed).\
-   Always verify critical health decisions with a qualified healthcare
    professional.

------------------------------------------------------------------------

## 🛠 Tech Stack

-   **LLM**: GPT-4 (via OpenAI API)\
-   **RAG**: LangChain + Pinecone + OpenAI Embeddings\
-   **Backend**: FastAPI\
-   **Frontend**: React\
-   **Deployment**: Docker, GitHub Actions (optional)

------------------------------------------------------------------------

## 📊 Future Improvements

-   Show **confidence scores** with answers\
-   Highlight **source documents** for transparency\
-   Enable **continuous document ingestion** (watch folder / API)

------------------------------------------------------------------------

## 👨‍💻 Author

Built by \[Shivansh Bajar\] ✨\
For educational and portfolio purposes.
