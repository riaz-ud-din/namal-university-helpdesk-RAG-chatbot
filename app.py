import streamlit as st

import config
from llm import ask_llm
from rag import Retriever

st.set_page_config(page_title="Namal University Help Desk", page_icon="🎓")
st.title("🎓 Namal University Help Desk")
st.caption("Ask about attendance, fees, exams, the library or the hostel. "
           "Each question is answered on its own.")


@st.cache_resource(show_spinner="Loading university documents...")
def load_retriever():
    return Retriever()


retriever = load_retriever()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Type your question", max_chars=config.MAX_QUESTION_CHARS)

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            chunks = retriever.search(question)
            answer = ask_llm(question, chunks) if chunks else config.NOT_FOUND
            if not answer or config.NOT_FOUND.lower() in answer.lower().replace("’", "'"):
                answer = config.NOT_FOUND
            else:
                sources = sorted({c["source"] for c in chunks})
                answer += "\n\n**Sources:** " + ", ".join(sources)
        except Exception as error:
            print(error)
            answer = "Sorry, something went wrong. Please try again shortly."
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
