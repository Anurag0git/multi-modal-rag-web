# Local RAG: Offline AI Assistant

## 🧠 Project Overview
 
Demo: https://drive.google.com/file/d/1gTwUf9M5oKh9R0w57YWwdlrHpbJqMgoX/view?usp=drive_link


**Secure Local RAG** is a 100% offline, air-gapped Retrieval-Augmented Generation (RAG) pipeline designed for enterprise environments. It enables users to perform semantic search and conversational Q&A over sensitive PDF documents without sending any data to external cloud APIs like OpenAI or Pinecone.

The project architecture has been evolved from a CLI tool into a unified **Flask** web application to provide a modern, browser-based interface while maintaining a strictly local tech stack.

---

## 🌟 Key Features

* **100% Offline & Air-Gapped:** Bypasses corporate firewalls and SSL interception by running entirely on local hardware.
* **Data Privacy:** No document data or user queries ever leave the local machine.
* **Voice-Enabled:** Hands-free interaction using browser-native speech-to-text capabilities.
* **Monolithic Flask Architecture:** A simplified, single-server setup that combines the Python backend and HTML frontend.
* **Semantic Retrieval:** Uses FAISS for optimized, dependency-light vector searching.

---

## 🛠️ Tech Stack

* **Framework:** Flask (Python 3.12+)
* **LLM Engine:** Ollama (Llama 3.2)
* **Embeddings:** `all-MiniLM-L6-v2` (Running locally on CPU)
* **Vector Database:** FAISS (Facebook AI Similarity Search)
* **Orchestration:** LangChain & LCEL (LangChain Expression Language)
* **Frontend:** HTML5, Tailwind CSS, JavaScript

---

## 🚀 Installation & Setup

### 1. Prerequisites

* [Ollama](https://ollama.com/) installed and running.
* Llama 3.2 model pulled: `ollama run llama3.2`.

### 2. Manual Model Setup (Air-Gapped Step)

To ensure functionality behind strict firewalls, the embedding model must be stored locally:

1. Create a folder named `local_minilm_model` in the root directory.
2. Download the `all-MiniLM-L6-v2` weights and config files into this folder.
3. Ensure a sub-folder `1_Pooling` exists with a `config.json` containing `"word_embedding_dimension": 384`.

### 3. Install Dependencies

```bash
pip install flask langchain langchain-community langchain-ollama langchain-huggingface faiss-cpu unstructured pdfminer.six sentence-transformers pymupdf

```

---

## 🔄 System Architecture

1. **Ingestion:** PDFs are uploaded via the UI and parsed using `PyMuPDF`.
2. **Chunking:** Documents are split into 1000-character chunks with a 200-character overlap.
3. **Vectorization:** Chunks are converted into embeddings via the local MiniLM model and stored in `faiss_db/`.
4. **Retrieval:** The system identifies the top 2 relevant chunks based on the user's query.
5. **Generation:** Llama 3.2 synthesizes a concise, professional answer using *only* the provided context.

---

## 🛑 Engineering Resolutions (Post-Mortem)

* **SSL Interception:** Resolved by abandoning automated HuggingFace downloads in favor of a local model directory.
* **Pydantic Conflicts:** Replaced ChromaDB with FAISS to bypass typing errors and maintain a near-zero external dependency profile.
* **Mathematical Flattening:** Leveraged the LLM's pre-training to act as a "semantic autocorrect" for complex academic PDF text that appears mangled during parsing.
* **Legacy API Failures:** Rewrote the generation pipeline using **Pure LCEL** to ensure compatibility with bleeding-edge Python versions (3.14+).

---

## 👤 Author

**Anurag Lashkare**
