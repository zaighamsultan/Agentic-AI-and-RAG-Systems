# ============================================================
# PDF RAG CHATBOT
# Groq + Hugging Face Embeddings + Chroma
# ============================================================

import os
import warnings
import logging

import streamlit as st
from dotenv import load_dotenv

# ============================================================
# LANGCHAIN IMPORTS
# ============================================================

from langchain_groq import ChatGroq

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.document_loaders import PyPDFLoader

from langchain_community.vectorstores import Chroma

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser


# ============================================================
# LOAD .ENV
# ============================================================

load_dotenv()


# ============================================================
# DISABLE WARNINGS
# ============================================================

warnings.filterwarnings("ignore")

logging.getLogger("transformers").setLevel(logging.ERROR)
logging.getLogger("sentence_transformers").setLevel(logging.ERROR)


# ============================================================
# STREAMLIT CONFIG
# ============================================================

st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📄",
    layout="centered"
)


# ============================================================
# TITLE
# ============================================================

st.title("📄 PDF RAG Chatbot")

st.write(
    "Ask questions about your PDF using "
    "Groq + Hugging Face Embeddings + Chroma."
)


# ============================================================
# GROQ API KEY
# ============================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


if not GROQ_API_KEY:

    st.error(
        "❌ GROQ_API_KEY was not found.\n\n"
        "Please add your Groq API key to the .env file."
    )

    st.stop()


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# DISPLAY PREVIOUS MESSAGES
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ============================================================
# CREATE VECTOR STORE
# ============================================================

@st.cache_resource
def get_vectorstore():

    # --------------------------------------------------------
    # PDF LOCATION
    # --------------------------------------------------------

    pdf_path = "./Zaigham-Ali-Resume.pdf"


    # --------------------------------------------------------
    # CHECK PDF
    # --------------------------------------------------------

    if not os.path.exists(pdf_path):

        raise FileNotFoundError(
            f"""
PDF file not found:

{pdf_path}

Make sure that Zaigham-Ali-Resume.pdf
is in the same folder as chatbotcustompdf.py.
"""
        )


    # --------------------------------------------------------
    # LOAD PDF
    # --------------------------------------------------------

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()


    if not documents:

        raise ValueError(
            "The PDF contains no readable text."
        )


    # --------------------------------------------------------
    # SPLIT DOCUMENT
    # --------------------------------------------------------

    text_splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,

        chunk_overlap=100
    )


    chunks = text_splitter.split_documents(
        documents
    )


    if not chunks:

        raise ValueError(
            "No text chunks were created from the PDF."
        )


    # --------------------------------------------------------
    # HUGGING FACE EMBEDDINGS
    # --------------------------------------------------------

    embeddings = HuggingFaceEmbeddings(

        model_name="sentence-transformers/all-MiniLM-L12-v2"
    )


    # --------------------------------------------------------
    # CREATE CHROMA VECTOR DATABASE
    # --------------------------------------------------------

    vectorstore = Chroma.from_documents(

        documents=chunks,

        embedding=embeddings
    )


    return vectorstore


# ============================================================
# LOAD VECTOR STORE
# ============================================================

try:

    with st.spinner(
        "📚 Loading PDF knowledge base..."
    ):

        vectorstore = get_vectorstore()

except Exception as e:

    st.error(
        f"❌ Failed to load PDF:\n\n{str(e)}"
    )

    st.stop()


# ============================================================
# CREATE GROQ MODEL
# ============================================================

llm = ChatGroq(

    api_key=GROQ_API_KEY,

    model="openai/gpt-oss-20b",

    temperature=0
)


# ============================================================
# RAG PROMPT
# ============================================================

rag_prompt = ChatPromptTemplate.from_template(
    """
You are a helpful AI assistant.

Answer the user's question using ONLY the
information provided in the context below.

If the answer cannot be found in the context,
clearly say that the information is not available
in the provided PDF.

Do not invent or hallucinate information.

Context:
{context}

Question:
{question}

Answer:
"""
)


# ============================================================
# RETRIEVER
# ============================================================

retriever = vectorstore.as_retriever(

    search_kwargs={
        "k": 3
    }
)


# ============================================================
# CHAT INPUT
# ============================================================

prompt = st.chat_input(
    "Ask something about the PDF..."
)


# ============================================================
# PROCESS QUESTION
# ============================================================

if prompt:

    # --------------------------------------------------------
    # SHOW USER MESSAGE
    # --------------------------------------------------------

    with st.chat_message("user"):

        st.markdown(prompt)


    # --------------------------------------------------------
    # SAVE USER MESSAGE
    # --------------------------------------------------------

    st.session_state.messages.append({

        "role": "user",

        "content": prompt
    })


    try:

        # ====================================================
        # RETRIEVE RELEVANT DOCUMENTS
        # ====================================================

        with st.spinner(
            "🔎 Searching the PDF..."
        ):

            retrieved_docs = retriever.invoke(
                prompt
            )


        # ====================================================
        # BUILD CONTEXT
        # ====================================================

        context = "\n\n".join(

            document.page_content

            for document in retrieved_docs
        )


        # ====================================================
        # CREATE PROMPT
        # ====================================================

        messages = rag_prompt.invoke({

            "context": context,

            "question": prompt
        })


        # ====================================================
        # ASK GROQ
        # ====================================================

        with st.spinner(
            "🤖 Generating answer..."
        ):

            response = llm.invoke(
                messages
            )


        # ====================================================
        # EXTRACT RESPONSE
        # ====================================================

        answer = response.content


        # ====================================================
        # DISPLAY ANSWER
        # ====================================================

        with st.chat_message("assistant"):

            st.markdown(answer)


        # ====================================================
        # SAVE ANSWER
        # ====================================================

        st.session_state.messages.append({

            "role": "assistant",

            "content": answer
        })


        # ====================================================
        # SHOW SOURCES
        # ====================================================

        if retrieved_docs:

            with st.expander(
                "📚 Sources"
            ):

                for i, document in enumerate(
                    retrieved_docs,
                    start=1
                ):

                    page_number = (
                        document.metadata.get(
                            "page",
                            "Unknown"
                        )
                    )

                    st.write(
                        f"**Source {i} — Page "
                        f"{page_number + 1 if isinstance(page_number, int) else page_number}**"
                    )

                    st.write(
                        document.page_content[:500]
                    )

                    st.divider()


    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except Exception as e:

        st.error(
            f"❌ Error while processing your question:\n\n{str(e)}"
        )