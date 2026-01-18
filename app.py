import streamlit as st
from services.pdf_service import get_pdf_text
from services.chunk_service import get_text_chunks
from services.vector_service import create_vector_store
from services.qa_service import run_query
from config import DEFAULT_SIMILARITY_THRESHOLD

def main():
    st.set_page_config(page_title="PDF Chat")
    st.header("Chat with PDF")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # ───────── Sidebar ─────────
    with st.sidebar:
        st.title("PDF Settings / Upload")

        files = st.file_uploader(
            "Upload PDFs",
            accept_multiple_files=True
        )

        if st.button("Process PDFs"):
            if not files:
                st.warning("Upload PDFs first")
                return

            with st.spinner("Processing PDFs..."):
                pages = get_pdf_text(files)
                chunks, metas = get_text_chunks(pages)
                create_vector_store(chunks, metas)
                st.success("PDFs processed! Ready to chat.")

        similarity_percent = st.slider(
            "Similarity Threshold (lower = stricter match)",
            min_value=0,
            max_value=100,
            value=int(DEFAULT_SIMILARITY_THRESHOLD * 100),
            step=5
        )

        if st.button("Clear Chat Memory"):
            st.session_state.chat_history = []
            st.success("Chat memory cleared!")

    # ───────── User Question ─────────
    user_question = st.text_input("Ask a question about your PDFs:")

    if user_question:
        answer = run_query(
            user_question,
            similarity_percent=similarity_percent
        )

        # Save chat history (optional)
        st.session_state.chat_history.append((user_question, answer))

        # Display answer
        st.subheader("💬 Answer")
        st.text_area("Response", answer, height=300)

        # Display chat history
        st.subheader("🧠 Chat History")
        for i, (q, a) in enumerate(st.session_state.chat_history):
            with st.expander(f"Turn {i+1}"):
                st.write("**Q:**", q)
                st.write("**A:**", a)

if __name__ == "__main__":
    main()
