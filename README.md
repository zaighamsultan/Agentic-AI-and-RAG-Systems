First run :
- pip install pipenv
- pipenv install streamlit langchain_groq langchain_community pypdf sentence-transformers
- pipenv shell
- streamlit run chatbotui.py

2-connect to llm : langchain groq
- pipenv run streamlit run chatbotcustompdf.py
[[source]]
url = "https://pypi.org/simple"
verify_ssl = true
name = "pypi"

[packages]
streamlit = "*"
langchain-groq = "*"
langchain-community = "*"
pypdf = "*"
sentence-transformers = "*"

[dev-packages]

[requires]
python_version = "3.11"

