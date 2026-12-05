"""Interface Streamlit pour dialoguer avec un modèle local."""
import ollama
import pandas as pd
import streamlit as st

from llm_lab.client import generate

st.set_page_config(page_title="ENSET · Chatbot local", page_icon="💬", layout="wide")
st.markdown("""<style>
.block-container {max-width:1120px;padding-top:2.5rem;}
h1 {letter-spacing:-.035em;} [data-testid="stSidebar"] {border-right:1px solid #e7e2d8;}
div[data-testid="stMetric"] {background:#f2f1eb;padding:12px;border-radius:10px;}
</style>""", unsafe_allow_html=True)
st.title("ENSET Chatbot")
st.caption("Un espace pour échanger avec vos modèles locaux et comparer leurs réponses.")

with st.sidebar:
    st.header("Votre espace")
    st.subheader("Paramètres de génération")
    temperature = st.slider("Température", 0.0, 2.0, 0.7, 0.1)
    top_k = st.slider("Top-k", 1, 100, 40)
    top_p = st.slider("Top-p", 0.0, 1.0, 0.9, 0.05)
    max_tokens = st.slider("Nombre maximal de tokens", 1, 2048, 512)
options = dict(temperature=temperature, top_k=top_k, top_p=top_p, num_predict=max_tokens)
try:
    models = [m.model for m in ollama.list().models]
except Exception as exc:
    st.error("Le service Ollama est inaccessible. Démarrez Ollama, puis rechargez cette page.")
    st.caption(str(exc))
    st.stop()
if not models:
    st.warning("Aucun modèle installé. Installez les modèles avec ollama pull llama3.2 et ollama pull qwen:0.5b.")
    st.stop()

selected_model = st.sidebar.selectbox("Modèle", models)
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Que voulez-vous me demander ?")
if prompt:
    messages = st.session_state.messages + [{"role": "user", "content": prompt}]
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        placeholder = st.empty()
        try:
            with st.spinner(f"{selected_model} prépare sa réponse…"):
                text, metrics = generate(selected_model, messages, options, placeholder.markdown)
        except Exception as exc:
            st.error(f"La génération a échoué pour {selected_model} : {exc}")
            text, metrics = None, None
    if text is not None:
        st.session_state.messages = messages + [{"role": "assistant", "content": text}]
        st.session_state.metrics = [metrics]
        st.rerun()

if st.session_state.get("metrics"):
    st.subheader("Mesures de génération")
    frame = pd.DataFrame(st.session_state.metrics)
    st.dataframe(frame[["Modèle", "Temps (s)", "Tokens", "Tokens/s", "TTFT (s)"]].round(3), hide_index=True, width="stretch")
