
import streamlit as st
import tempfile
import os
import hashlib

from pdf_loader import load_pdf_pages
from text_splitter import split_pages
from embedding import create_embeddings
from faiss_store import create_faiss_index
from rag import ask_question


st.set_page_config(
    page_title="AI PDF Chatbot",
    page_icon="📄"
)

st.title("📄 AI PDF Question-Answering Chatbot")

st.write("Upload multiple PDF files and ask questions.")

uploaded_files = st.file_uploader(
    "Upload your PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_key" not in st.session_state:
    st.session_state.processed_key = None


if uploaded_files:

    file_data = [
        (file.name, file.getvalue())
        for file in uploaded_files
    ]

    fingerprint = hashlib.sha256(
        b"".join(
            name.encode() + data
            for name, data in file_data
        )
    ).hexdigest()

    if fingerprint != st.session_state.processed_key:

        with st.spinner("Processing your PDF files..."):

            try:
                all_pages = []

                for filename, data in file_data:

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(data)
                        temp_path = temp_file.name

                    try:
                        pages = load_pdf_pages(temp_path)

                        for page in pages:
                            all_pages.append({
                                "filename": filename,
                                "page": page["page"],
                                "text": page["text"]
                            })

                    finally:
                        os.remove(temp_path)

                chunks, sources = split_pages(all_pages)

                if not chunks:
                    raise ValueError("No text found in uploaded PDFs.")

                embeddings = create_embeddings(chunks)

                index = create_faiss_index(embeddings)

                st.session_state.chunks = chunks
                st.session_state.sources = sources
                st.session_state.index = index
                st.session_state.processed_key = fingerprint
                st.session_state.messages = []

                st.success(
                    f"{len(uploaded_files)} PDF files processed successfully!"
                )

                st.write("Total Pages:", len(all_pages))
                st.write("Total Chunks:", len(chunks))

            except Exception as e:
                st.error(f"PDF Processing Error: {e}")

                st.session_state.processed_key = None


if (
    uploaded_files
    and st.session_state.processed_key is not None
):

    st.success("Your PDFs are ready. Ask your questions!")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])

            if message.get("sources"):

                for source in message["sources"]:

                    st.caption(
                        f"Source: {source['filename']} | "
                        f"Page: {source['page']}"
                    )

    question = st.chat_input(
        "Ask a question about your PDFs..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    answer, selected_sources = ask_question(
                        question,
                        st.session_state.chunks,
                        st.session_state.sources,
                        st.session_state.index
                    )

                    st.write(answer)

                    for source in selected_sources:

                        st.caption(
                            f"Source: {source['filename']} | "
                            f"Page: {source['page']}"
                        )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": selected_sources
                    })

                except Exception as e:
                    st.error(f"Error: {e}")
