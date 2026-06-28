# RAG Templates

A collection of Retrieval-Augmented Generation (RAG) application templates built using **FastAPI**, **Streamlit**, **LangChain**, **FAISS**, and modern open-source LLMs.

The goal of this repository is to provide production-ready starter templates for building document Q&A systems and other RAG-based applications.

---

## Features

* 📄 PDF document ingestion
* ✂️ Automatic document chunking
* 🧠 Sentence Transformer embeddings
* 🗂️ FAISS vector database
* 🔍 Semantic search
* 🤖 LLM-powered question answering
* ⚡ FastAPI backend
* 🎨 Streamlit frontend
* 🔧 Modular service-based architecture

---

## Project Structure

```
Rag_Templates/
│
├── backend/
│   ├── api/
│   ├── services/
│   ├── models/
│   ├── data/
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── vectorstore/
├── .env.example
├── .gitignore
└── README.md
```

---

## Tech Stack

* Python 3.12+ (Recommended)
* FastAPI
* Streamlit
* LangChain
* FAISS
* Sentence Transformers
* Hugging Face
* Ollama (optional)
* OpenAI / Azure OpenAI (optional)

---

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd Rag_Templates
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment.

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file from the provided example.

```bash
cp .env.example .env
```

Example:

```env
MODEL_NAME=llama3.2
OLLAMA_BASE_URL=http://localhost:11434

VECTOR_DB_PATH=vectorstore
DATA_PATH=data
```

---

## Running the Application

### Start the FastAPI backend

```bash
cd backend
uvicorn main:app --reload
```

### Start the Streamlit frontend

```bash
cd frontend
streamlit run streamlit_app.py
```

---

## How It Works

1. Upload a PDF document.
2. Extract text from the document.
3. Split text into chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in FAISS.
6. Retrieve relevant chunks based on user queries.
7. Use an LLM to generate context-aware answers.

---

## Contributing

Contributions, feature requests, and bug reports are welcome.

Feel free to open an issue or submit a pull request.

---

## License

This project is licensed under the MIT License.
