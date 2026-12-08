import streamlit as st
from core import pdf_parser , summarizer

st.set_page_config(page_title="PDF Summarizer", page_icon="📄", layout="wide")

st.title("PDF Summarizer")
st.write("Upload a PDF file and get a summary of its content.")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    col1, col2 = st.columns([1,3])
    with col1:
        target_lang = st.selectbox("Output Language",["English","日本語","简体中文"])
    with col2:
        st.write("")
        st.write("")
        run_btn = st.button("Summarize")

    if run_btn:
        with st.spinner("Extracting text from PDF and generating summrary by Gemini..."):
            paper_text = pdf_parser.extract_text_from_pdf(uploaded_file)

            if not paper_text.strip():
                st.error("Could not extract any text from the PDF. Please make sure the PDF is not scanned or image-based")
            else:
                summary = summarizer.summarize_paper(paper_text, language=target_lang)
                st.write_stream(summary)
                st.success("Summary generated successfully!")
                st.markdown("---")
