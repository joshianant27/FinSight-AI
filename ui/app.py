import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from vectorstore.retriever import retrieve_relevant_articles, generate_answer

st.set_page_config(
    page_title="FinSight AI",
    page_icon="📈",
    layout="centered"
)

st.title("📈 FinSight AI")
st.caption("Ask anything about Indian financial markets, answers grounded in real news articles.")
st.markdown("**Try asking:**")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("Why did Nifty fall?"):
        st.session_state.example = "Why did Nifty fall this week?"
with col2:
    if st.button("RBI's latest decision?"):
        st.session_state.example = "What is RBI's latest decision?"
with col3:
    if st.button("IT sector performance?"):
        st.session_state.example = "How is the IT sector performing?"
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about Indian markets..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching news articles..."):
            articles = retrieve_relevant_articles(prompt)
            answer = generate_answer(prompt, articles)

        st.markdown(answer)

        with st.expander("Sources"):
            for article in articles:
                st.markdown(f"- [{article['metadata']['title']}]({article['metadata']['url']}) — *{article['metadata']['source']}*")

    st.session_state.messages.append({"role": "assistant", "content": answer})