# Agentic-AI-and-RAG-Systems
Agentic AI and RAG Systems : Built multi-agent RAG systems using LangChain and LangGraph for autonomous, multi-step reasoning over private PDF knowledge bases — applying prompt engineering, Llama 3.1 via the Groq API as the reasoning engine, and AstraDB for vector-based retrieval. Chatbot with custom pdf insightful chat responses.
# PDF RAG Chatbot

![Agentic AI and RAG Systems](https://github.com/zaighamsultan/Agentic-AI-and-RAG-Systems/blob/main/image1.png?raw=true)

A PDF-based **Retrieval-Augmented Generation (RAG) chatbot** built with **Python, Streamlit, LangChain, Groq, Hugging Face Embeddings, and ChromaDB**.

The application allows users to ask questions about information contained in a PDF document. The PDF is loaded, split into smaller chunks, converted into embeddings, stored in ChromaDB, and relevant information is retrieved whenever the user asks a question.

---

## 🚀 Features

* 📄 Load and read PDF documents
* ✂️ Split PDF text into smaller chunks
* 🧠 Generate embeddings using Hugging Face Sentence Transformers
* 🗄️ Store embeddings in ChromaDB
* 🔎 Retrieve relevant PDF content based on user questions
* 🤖 Generate answers using Groq LLM
* 💬 Interactive Streamlit chatbot interface
* 🔐 Store the Groq API key securely in `.env`
* 🐍 Manage the project environment using Pipenv

---

## 🛠️ Technologies Used

* **Python 3.11**
* **Streamlit**
* **LangChain**
* **LangChain-Groq**
* **LangChain-HuggingFace**
* **LangChain Community**
* **Hugging Face Sentence Transformers**
* **ChromaDB**
* **PyPDF**
* **python-dotenv**
* **Groq LLM**

### LLM

This project uses:

```text
openai/gpt-oss-20b
```

through Groq.

### Embedding Model

The project uses:

```text
sentence-transformers/all-MiniLM-L12-v2
```

---

# 📁 Project Structure

```text
Agentic AI and RAG Systems/
│
├── chatbotui.py
├── chatbotcustompdf.py
├── Zaigham-Ali-Resume.pdf
├── .env
├── .gitignore
├── Pipfile
└── Pipfile.lock
```

### File Description

| File                     | Description                                               |
| ------------------------ | --------------------------------------------------------- |
| `chatbotui.py`           | Basic Streamlit chatbot                                   |
| `chatbotcustompdf.py`    | PDF-based RAG chatbot                                     |
| `Zaigham-Ali-Resume.pdf` | PDF used as the knowledge source                          |
| `.env`                   | Stores the Groq API key                                   |
| `.gitignore`             | Prevents sensitive/unnecessary files from being committed |
| `Pipfile`                | Project dependencies and Python version                   |
| `Pipfile.lock`           | Locked dependency information                             |

---

# ⚙️ Requirements

Before starting, make sure you have:

* Python 3.11
* pip
* Pipenv
* Groq API key

Check your Python version:

```bash
python --version
```

Expected:

```text
Python 3.11.x
```

---

# 1️⃣ Install Pipenv

If Pipenv is not already installed:

```bash
pip install pipenv
```

Verify the installation:

```bash
pipenv --version
```

---

# 2️⃣ Open the Project Directory

Open your terminal and navigate to the project directory:

```bash
cd "C:\Users\DELL\Desktop\Agentic AI and RAG Systems"
```

---

# 3️⃣ Install Project Dependencies

Install all required packages using Pipenv:

```bash
pipenv install streamlit langchain-groq langchain-community langchain-huggingface langchain-text-splitters langchain-chroma chromadb pypdf sentence-transformers python-dotenv
```

### Installed Packages

```text
streamlit
langchain-groq
langchain-community
langchain-huggingface
langchain-text-splitters
langchain-chroma
chromadb
pypdf
sentence-transformers
python-dotenv
```

---

# 4️⃣ Activate the Pipenv Environment

Activate the virtual environment:

```bash
pipenv shell
```

After activation, you can run commands directly.

For example:

```bash
streamlit run chatbotui.py
```

You can also run commands without activating the shell by using:

```bash
pipenv run <command>
```

For example:

```bash
pipenv run streamlit run chatbotcustompdf.py
```

---

# 5️⃣ Configure Groq API Key

Create a file named:

```text
.env
```

in the root directory of the project.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace:

```text
your_groq_api_key_here
```

with your actual Groq API key.

The application loads the API key using:

```python
from dotenv import load_dotenv

load_dotenv()
```

and:

```python
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
```

---

# 🔐 Security

Never upload your `.env` file or Groq API key to GitHub.

Create a `.gitignore` file:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

---

# 6️⃣ Run the Basic Chatbot

The basic chatbot application is located in:

```text
chatbotui.py
```

Run it with:

```bash
streamlit run chatbotui.py
```

Or:

```bash
pipenv run streamlit run chatbotui.py
```

Streamlit will start a local web server.

Usually the application will be available at:

```text
http://localhost:8501
```

---

# 7️⃣ Connect the Application to Groq

The project uses LangChain-Groq to connect to the Groq LLM.

Example:

```python
from langchain_groq import ChatGroq

groq_chat = ChatGroq(
    api_key=GROQ_API_KEY,
    model="openai/gpt-oss-20b",
    temperature=0
)
```

The API key is loaded from the `.env` file.

---

# 8️⃣ Run the PDF RAG Chatbot

The PDF RAG chatbot is located in:

```text
chatbotcustompdf.py
```

Before running it, make sure your PDF exists:

```text
Zaigham-Ali-Resume.pdf
```

The recommended project structure is:

```text
Agentic AI and RAG Systems/
│
├── chatbotcustompdf.py
└── Zaigham-Ali-Resume.pdf
```

Run the application:

```bash
pipenv run streamlit run chatbotcustompdf.py
```

Or, if the Pipenv environment is already activated:

```bash
streamlit run chatbotcustompdf.py
```

---

# 🧠 How the PDF RAG System Works

The application follows this pipeline:

```text
                    PDF
                     │
                     ▼
              PyPDFLoader
                     │
                     ▼
              Extract Text
                     │
                     ▼
       Recursive Text Splitter
                     │
                     ▼
               Text Chunks
                     │
                     ▼
        Hugging Face Embeddings
                     │
                     ▼
                ChromaDB
                     │
                     ▼
            Vector Database
                     │
                     ▼
              User Question
                     │
                     ▼
               Retriever
                     │
                     ▼
          Relevant PDF Chunks
                     │
                     ▼
               Groq LLM
                     │
                     ▼
              Final Answer
```

---

# 🔍 What is RAG?

RAG stands for:

**Retrieval-Augmented Generation**

Instead of asking the LLM to answer a question only from its general training knowledge, the application first searches the PDF for relevant information.

The retrieved information is then provided to the LLM as context.

The process is:

```text
User Question
      ↓
Search Vector Database
      ↓
Retrieve Relevant PDF Content
      ↓
Add Content to Prompt
      ↓
Send Context + Question to Groq
      ↓
Generate Answer
```

This approach is useful for:

* Resumes
* Company documentation
* Research papers
* Books
* Reports
* Manuals
* Technical documentation
* Knowledge bases
* Private documents

---

# 🧩 PDF Loading

The PDF is loaded using `PyPDFLoader`:

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    "./Zaigham-Ali-Resume.pdf"
)

documents = loader.load()
```

The loader extracts the text from the PDF.

---

# ✂️ Text Splitting

Large documents are divided into smaller chunks using:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)
```

### Chunk Size

```text
1000
```

Each chunk contains approximately 1000 characters/tokens depending on the splitter's behavior.

### Chunk Overlap

```text
100
```

The overlap helps preserve context between neighboring chunks.

---

# 🧠 Hugging Face Embeddings

The project uses:

```python
from langchain_huggingface import HuggingFaceEmbeddings
```

The embedding model is:

```text
sentence-transformers/all-MiniLM-L12-v2
```

Example:

```python
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L12-v2"
)
```

The embedding model converts text into numerical vectors.

These vectors allow the system to perform semantic similarity searches.

---

# 🗄️ ChromaDB

ChromaDB is used as the vector database.

Example:

```python
from langchain_community.vectorstores import Chroma

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings
)
```

The vector database allows the application to find the PDF chunks that are most relevant to the user's question.

---

# 🔎 Retrieval

The application creates a retriever:

```python
retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
)
```

The value:

```text
k = 3
```

means that the system retrieves the three most relevant document chunks.

---

# 🤖 Groq LLM

The project uses Groq through LangChain:

```python
from langchain_groq import ChatGroq
```

The model is:

```text
openai/gpt-oss-20b
```

Configuration:

```python
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="openai/gpt-oss-20b",
    temperature=0
)
```

Setting:

```text
temperature=0
```

helps produce more consistent and focused responses.

---

# 📝 RAG Prompt

The retrieved PDF information is passed to the LLM as context.

Conceptually:

```text
Context:
Relevant information retrieved from the PDF

Question:
User's question

Answer:
LLM-generated response
```

The chatbot is instructed to answer using the retrieved PDF information and avoid inventing information that is not present in the document.

---

# 📦 Pipfile

The project's `Pipfile` should contain:

```toml
[[source]]
url = "https://pypi.org/simple"
verify_ssl = true
name = "pypi"

[packages]
streamlit = "*"
langchain-groq = "*"
langchain-community = "*"
langchain-huggingface = "*"
langchain-text-splitters = "*"
langchain-chroma = "*"
chromadb = "*"
pypdf = "*"
sentence-transformers = "*"
python-dotenv = "*"

[dev-packages]

[requires]
python_version = "3.11"
```

After modifying the `Pipfile`, install the dependencies with:

```bash
pipenv install
```

---

# 🧪 Verify Installation

You can verify Hugging Face Embeddings:

```bash
pipenv run python -c "from langchain_huggingface import HuggingFaceEmbeddings; print('HuggingFaceEmbeddings OK')"
```

Expected:

```text
HuggingFaceEmbeddings OK
```

Verify ChromaDB:

```bash
pipenv run python -c "import chromadb; print('ChromaDB OK')"
```

Expected:

```text
ChromaDB OK
```

Verify all major RAG imports:

```bash
pipenv run python -c "from langchain_groq import ChatGroq; from langchain_huggingface import HuggingFaceEmbeddings; from langchain_community.document_loaders import PyPDFLoader; from langchain_community.vectorstores import Chroma; from langchain_text_splitters import RecursiveCharacterTextSplitter; import chromadb; print('ALL RAG IMPORTS OK')"
```

Expected:

```text
ALL RAG IMPORTS OK
```

---

# ❗ Common Errors

## `ModuleNotFoundError: No module named 'chromadb'`

Install ChromaDB:

```bash
pipenv install chromadb
```

Then verify:

```bash
pipenv run python -c "import chromadb; print('ChromaDB OK')"
```

---

## `ImportError: cannot import name 'HuggingFaceEmbeddings'`

Do not use the old import:

```python
from langchain.embeddings import HuggingFaceEmbeddings
```

Use:

```python
from langchain_huggingface import HuggingFaceEmbeddings
```

Install the integration:

```bash
pipenv install langchain-huggingface
```

---

## `ModuleNotFoundError: No module named 'langchain.chains'`

Avoid relying on:

```python
from langchain.chains import RetrievalQA
```

The PDF chatbot uses the newer LangChain retrieval approach instead of the older `RetrievalQA` import.

---

## `PDF file not found`

Make sure the PDF exists:

```text
Zaigham-Ali-Resume.pdf
```

and is located in the project directory.

---

## `GROQ_API_KEY was not found`

Check that `.env` exists in the project root:

```text
Agentic AI and RAG Systems/
│
├── .env
├── chatbotui.py
└── chatbotcustompdf.py
```

The `.env` file should contain:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

# 🚀 Quick Start

For a new installation:

```bash
pip install pipenv
```

Navigate to the project:

```bash
cd "C:\Users\DELL\Desktop\Agentic AI and RAG Systems"
```

Install dependencies:

```bash
pipenv install streamlit langchain-groq langchain-community langchain-huggingface langchain-text-splitters langchain-chroma chromadb pypdf sentence-transformers python-dotenv
```

Activate the environment:

```bash
pipenv shell
```

Configure your `.env` file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Run the basic chatbot:

```bash
streamlit run chatbotui.py
```

Run the PDF RAG chatbot:

```bash
streamlit run chatbotcustompdf.py
```

Or run it without activating the Pipenv shell:

```bash
pipenv run streamlit run chatbotcustompdf.py
```

---

# 📌 Complete Architecture

```text
┌─────────────────────────────┐
│       Streamlit UI          │
│       chatbotcustompdf.py   │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│       User Question         │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│        Retriever            │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│         ChromaDB            │
│      Vector Database        │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│ Relevant PDF Chunks         │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│       RAG Prompt            │
│ Context + User Question     │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│       Groq LLM              │
│    GPT-OSS-20B              │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│       Final Answer          │
└─────────────────────────────┘
```

---

# 📚 Main Technologies

```text
Python 3.11
│
├── Streamlit
│   └── User Interface
│
├── LangChain
│   └── RAG Application Framework
│
├── LangChain-Groq
│   └── Groq LLM Integration
│
├── Groq
│   └── GPT-OSS-20B
│
├── PyPDF
│   └── PDF Text Extraction
│
├── RecursiveCharacterTextSplitter
│   └── Document Chunking
│
├── Hugging Face
│   └── Text Embeddings
│
└── ChromaDB
    └── Vector Storage & Retrieval
```

---

# 👨‍💻 Author

**Zaigham Ali**

Software Engineer | AI Engineer | Backend Developer

This project demonstrates a practical implementation of **Retrieval-Augmented Generation (RAG)** using modern LangChain components, Groq LLMs, Hugging Face embeddings, and ChromaDB.
