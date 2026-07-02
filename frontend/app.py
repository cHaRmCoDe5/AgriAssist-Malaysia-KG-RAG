import os
import sys
import time
import streamlit as st

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

from frontend.services.pipeline_service import ask_agriassist

st.set_page_config(
    page_title="AgriAssist Malaysia",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

try:
    with open("frontend/styles/style.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except Exception:
    pass

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_response" not in st.session_state:
    st.session_state.last_response = None

if "selected_question" not in st.session_state:
    st.session_state.selected_question = ""

st.markdown("""
<div class="main-header">
<h1>🌾 AgriAssist Malaysia</h1>
<p>Hybrid Knowledge Graph + Vector RAG Assistant</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🌾 AgriAssist")
    st.caption("Malaysia Agriculture KG-RAG Assistant")

    st.markdown("### 🌍 Answer Language")
    language = st.radio(
        "",
        ["English", "Bahasa Melayu", "Tamil"]
    )

    st.divider()

    st.markdown("### 💡 Suggested Questions")
    suggestions = [
        "How do I apply for myGAP?",
        "What is the fee for myGAP?",
        "Who is eligible for PA examination?",
        "Who should I contact for PA examination?",
        "What are the regulations for PA?",
        "What are the benefits of myGAP?",
        "Who won yesterday football match?"
    ]

    for q in suggestions:
        if st.button(q, use_container_width=True):
            st.session_state.selected_question = q

    st.divider()

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_response = None
        st.session_state.selected_question = ""
        st.rerun()

    st.divider()

    st.markdown("### 🧠 System")
    st.success("Neo4j + FAISS + OpenAI")
    st.caption("Guardrails enabled")

main_col, side_col = st.columns([2.5, 1])

with main_col:
    st.markdown("## 💬 Ask AgriAssist")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask about myGAP, PA/APA examination, fees, eligibility, regulations...")

    if st.session_state.selected_question:
        question = st.session_state.selected_question
        st.session_state.selected_question = ""

    if question:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        start = time.time()

        with st.spinner("Searching Knowledge Graph and documents..."):
            response = ask_agriassist(question, language)

        latency = round(time.time() - start, 2)
        response["latency"] = latency

        st.session_state.last_response = response

        answer = response.get("answer", "No answer generated.")

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.markdown(answer)

    if st.session_state.last_response:
        response = st.session_state.last_response

        st.markdown("## 📚 Source Citations")

        citations = response.get("citations", [])

        if citations:
            for cite in citations:
                with st.expander(f"📄 {cite.get('citation_id')} — {cite.get('source_file')}"):
                    st.write("**Score:**", cite.get("score"))
                    st.write("**Preview:**")
                    st.write(cite.get("preview"))
        else:
            st.info("No citations available.")

        st.markdown("## 🕸 Retrieved Knowledge Graph")

        graph_results = response.get("graph_results", [])

        if graph_results:
            for item in graph_results:
                st.markdown(
                    f"""
                    <div class="retrieval-card">
                        <b>{item.get("main_topic_en")}</b><br>
                        ➜ {item.get("section_en")}<br>
                        <small>Score: {item.get("retrieval_score")}</small>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.info("No graph results found.")

with side_col:
    st.markdown("## 📊 Retrieval Metrics")

    response = st.session_state.last_response

    if response is None:
        st.info("Ask a question to see retrieval metrics.")
    else:
        graph_count = len(response.get("graph_results", []))
        vector_count = len(response.get("vector_results", []))
        citation_count = len(response.get("citations", []))
        latency = response.get("latency", "-")
        guardrail = response.get("guardrail", {}).get("message", "N/A")

        st.metric("Graph Nodes", graph_count)
        st.metric("Vector Docs", vector_count)
        st.metric("Citations", citation_count)
        st.metric("Latency", f"{latency}s")

        st.markdown("### 🛡 Guardrail")
        if response.get("guardrail", {}).get("allowed", True):
            st.success(guardrail)
        else:
            st.error(guardrail)

        st.markdown("### 🧠 Keywords")
        st.write(response.get("keywords", []))

        st.markdown("### 📄 Vector Documents")

        for doc in response.get("vector_results", []):
            metadata = doc.get("metadata", {})
            preview = metadata.get("text", "")[:220].replace("\n", " ")

            st.markdown(
                f"""
                <div class="source-card">
                    <b>{metadata.get("title") or metadata.get("doc_id")}</b><br>
                    <small>{metadata.get("source_file")}</small><br>
                    Score: {round(doc.get("score", 0), 4)}<br><br>
                    {preview}...
                </div>
                """,
                unsafe_allow_html=True
            )

st.markdown("---")
st.caption("AgriAssist Malaysia • Hybrid KG-RAG • Neo4j + FAISS + OpenAI")