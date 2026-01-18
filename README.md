# 📄 PDF Chat – Chat with Your PDFs

A **Streamlit application** that allows you to upload PDF documents and chat with them using **vector search** and **LLM-based question answering**. Built with **LangChain**, **FAISS**, and **Groq**.  

---

## 🚀 Features

- Upload multiple PDF files at once  
- Extract text and split into chunks with metadata  
- Store embeddings in **FAISS vector store**  
- Query PDFs using **Groq LLM**  
- Maintain **chat history** across queries  
- Show **relevance of source pages** for answers  
- Easily extendable for multi-user or API use  

---

## 📁 Project Structure

```

pdf_chat/
│
├── app.py                     # Streamlit UI (entry point)
├── config.py                  # Env & global config
├── .gitignore                 # Ignore sensitive / temp files
│
├── services/                  # Core services
│   ├── pdf_service.py
│   ├── chunk_service.py
│   ├── vector_service.py
│   ├── llm_service.py
│   └── qa_service.py
│
├── utils/                     # Helpers & logging
│   ├── logger.py
│   └── helpers.py
│
├── docs/                      # Project documentation
└── .env                       # API keys (GROQ_API_KEY)

````

---

## ⚡ Installation

1. Clone the repo:

```bash
git clone https://github.com/yourusername/pdf_chat.git
cd pdf_chat
````

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create `.env` file in root:

```
GROQ_API_KEY=your_groq_api_key_here
```

---

## 🖥 Running the App

```bash
streamlit run app.py
```

* Upload PDFs from the sidebar
* Ask questions in the text input
* View answers, relevance, and chat history

---

## 🔧 Configuration

All configurable variables are in `config.py`:

```python
GROQ_API_KEY       # Your Groq API key
FAISS_INDEX_PATH   # Path to store FAISS index
EMBEDDING_MODEL    # HuggingFace embedding model
LLM_MODEL          # Groq LLM model
```

---

## 🛠 Technology Stack

* **Python 3.11+**
* **Streamlit** – interactive UI
* **PyPDF2** – PDF text extraction
* **LangChain** – chaining LLMs and vector search
* **FAISS** – vector database
* **HuggingFace Embeddings** – text embeddings
* **Groq** – LLM for answering questions

---

## 💡 Usage Notes

* FAISS index is stored locally in `faiss_index/`
* Only content in uploaded PDFs will be used for answers
* Chat history persists during the session, can be cleared via sidebar
* If answer is not in the context, it will return:

```
⚠️ Answer is not available in the provided PDF context.
```

---

## 📖 Future Improvements

* Multi-user support with database
* Citation & page numbers in answers
* Reranking with hybrid search
* FastAPI backend + Streamlit frontend
* Dockerized deployment

