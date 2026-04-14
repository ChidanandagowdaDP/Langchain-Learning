
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()
llm=GoogleGenerativeAI(model="gemini-2.5-flash")

st.title(" 🤖 AskBuddy - QnA Bot")
st.markdown("My QnA bot with Langchain and Google Gemini !")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    role=message["role"]
    content=message["content"]
    st.chat_message(role).markdown(content)


query=st.chat_input("Ask me anything...")

if query:
    st.session_state.messages.append({"role":"user", "content":query})
    st.chat_message("User").markdown(query)
    result=llm.invoke(query)
    st.session_state.messages.append({"role":"ai", "content":result})
    st.chat_message("AI").markdown(result)



