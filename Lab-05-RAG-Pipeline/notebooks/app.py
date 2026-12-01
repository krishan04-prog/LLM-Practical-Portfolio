"""Step 3 – Chat window (Streamlit). Users can upload their own PDFs and ask questions about all documents."""
import os
import streamlit as st
from ingest import get_vectorstore, ingest_file
from rag_pipeline import answer_question
import config

st.set_page_config(page_title="University AI Assistant", page_icon="🎓")
st.title("🎓 University AI Assistant")
st.caption("Ask questions based on university documents")


@st.cache_resource
def load_vectorstore():
    return get_vectorstore()


vectorstore = load_vectorstore()

# ---- Sidebar: upload PDFs and list the documents in the database ----
with st.sidebar:
    st.header("📄 Documents")
    uploads = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True)
    if uploads and st.button("Add to knowledge base"):
        os.makedirs(config.DATA_DIR, exist_ok=True)
        for f in uploads:
            path = os.path.join(config.DATA_DIR, f.name)
            with open(path, "wb") as out:
                out.write(f.getbuffer())
            with st.spinner(f"Processing {f.name}..."):
                n = ingest_file(path, vectorstore)
            st.success(f"{f.name}: {n} chunks added" if n else f"{f.name}: already added")

    sources = sorted({m["source"] for m in vectorstore.get(include=["metadatas"])["metadatas"]})
    st.subheader(f"In the knowledge base ({len(sources)})")
    for s in sources:
        st.write(f"• {s}")

# ---- Chat ----
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Ask your university question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Searching the documents..."):
            answer, docs = answer_question(question, vectorstore=vectorstore)
        st.markdown(answer)
        if docs:
            with st.expander("Sources"):
                for d in docs:
                    st.markdown(f"**{d.metadata['source']}**, page {d.metadata['page']}")
                    st.caption(d.page_content[:300] + "...")
    st.session_state.messages.append({"role": "assistant", "content": answer})
