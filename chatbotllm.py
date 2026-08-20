import warnings
import logging
import os

import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

# Load variables from the .env file
load_dotenv()


# ============================================================
# CONFIGURATION
# ============================================================

warnings.filterwarnings("ignore")
logging.getLogger("transformers").setLevel(logging.ERROR)


# ============================================================
# GET GROQ API KEY
# ============================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error(
        "GROQ_API_KEY was not found.\n\n"
        "Please make sure your .env file contains:\n"
        "GROQ_API_KEY=your_api_key"
    )
    st.stop()


# ============================================================
# STREAMLIT PAGE
# ============================================================

st.set_page_config(
    page_title="Ask Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Ask Chatbot!")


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
# CHAT INPUT
# ============================================================

prompt = st.chat_input("Please pass your prompt here")


# ============================================================
# PROCESS USER PROMPT
# ============================================================

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )


    # ========================================================
    # PROMPT TEMPLATE
    # ========================================================

    groq_sys_prompt = ChatPromptTemplate.from_template(
        """
        You are a highly intelligent and helpful AI assistant.

        Give accurate, precise, and useful answers.

        Answer the user's question directly.
        Do not start with unnecessary small talk.

        User Question:
        {user_prompt}
        """
    )


    # ========================================================
    # GROQ MODEL
    # ========================================================

    model = "openai/gpt-oss-20b"


    # ========================================================
    # CREATE GROQ CHAT MODEL
    # ========================================================

    groq_chat = ChatGroq(
        api_key=GROQ_API_KEY,
        model=model,
        temperature=0.2
    )


    # ========================================================
    # CREATE LANGCHAIN CHAIN
    # ========================================================

    chain = (
        groq_sys_prompt
        | groq_chat
        | StrOutputParser()
    )


    # ========================================================
    # GENERATE RESPONSE
    # ========================================================

    try:

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = chain.invoke(
                    {
                        "user_prompt": prompt
                    }
                )

            st.markdown(response)


        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )


    except Exception as e:

        error_message = f"Error: {str(e)}"

        with st.chat_message("assistant"):
            st.error(error_message)