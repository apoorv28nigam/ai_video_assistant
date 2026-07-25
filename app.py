# pyrefly: ignore [missing-import]
import streamlit as st
from main import run_pipeline
from core.rag_engine import ask_question

from components.insight_cards import insight_cards
from components.transcript import transcript_viewer
from utils.pdf_export import generate_pdf

st.set_page_config(
    page_title="AI Video Assistant",
    layout="wide"
)

# ---------- CSS ----------
with open("styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------- Session ----------
if "result" not in st.session_state:
    st.session_state.result = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------- Header ----------
st.markdown("""
<div class="hero-container">
    <div class="hero-badge">Powered by Generative AI</div>
    <h1 class="hero-title">AI Video Assistant</h1>
    <p class="hero-subtitle">
        Understand, summarize, and chat with any video in seconds. 
        Simply paste a link or upload a file below.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- Video Input Card ----------
with st.container(border=True):
    st.markdown("<div class='card-title'>New Video Analysis</div>", unsafe_allow_html=True)
    
    left, right = st.columns([4, 1])
    
    with left:
        source = st.text_input(
            "YouTube URL or Local File",
            placeholder="https://youtube.com/watch?v=...",
            label_visibility="collapsed"
        )
    
    with right:
        language = st.selectbox(
            "Language",
            ["English", "Hinglish"],
            label_visibility="collapsed"
        )
    
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    
    if st.button("Analyze Video", use_container_width=True):
        if not source.strip():
            st.warning("Please enter a URL or file path.")
            st.stop()
        
        with st.spinner("Analyzing video..."):
            st.session_state.result = run_pipeline(source, language.lower())
            st.session_state.chat_history = []

# ---------- Results ----------
result = st.session_state.get("result")

if result is not None:
    st.markdown("<div class='space'></div>", unsafe_allow_html=True)
    
    # ---------- Export to PDF Button ----------
    col1, col2 = st.columns([4, 1])
    with col2:
        pdf_path = generate_pdf(result)
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
        st.download_button(
            label="Download as PDF",
            data=pdf_bytes,
            file_name="video_analysis_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    # ---------- Video Summary Card ----------
    st.markdown(f"""
    <div class='video-summary-card'>
        <div class='card-title'>Video Summary</div>
        <div class='text-bold' style='font-size:18px; margin-bottom: 8px;'>{result['title']}</div>
        <div class='text-muted' style='margin-bottom: 16px;'>Generated Analysis</div>
        <div>
{result['summary']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- Key Insights Card ----------
    with st.container(border=True):
        st.markdown("<div class='card-title'>Key Insights</div>", unsafe_allow_html=True)
        insight_cards(
            result["action_items"],
            result["key_decisions"],
            result["open_questions"],
        )

    # ---------- Transcript Card ----------
    with st.container(border=True):
        st.markdown("<div class='card-title'>Transcript</div>", unsafe_allow_html=True)
        transcript_viewer(result["transcript"])

    # ---------- AI Chat Card ----------
    with st.container(border=True):
        st.markdown("<div class='card-title'>Chat with AI</div>", unsafe_allow_html=True)
        st.markdown("<div class='text-muted' style='margin-bottom: 16px;'>Ask questions about the video content.</div>", unsafe_allow_html=True)
    
        # Display Chat History
        if st.session_state.chat_history:
            st.markdown("<div class='chat-container'>", unsafe_allow_html=True)
            for chat in st.session_state.chat_history:
                if chat["role"] == "user":
                    st.markdown(f"<div class='chat-bubble chat-user'>{chat['content']}</div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div class='chat-bubble chat-ai'>{chat['content']}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
    
        # Input Box
        question = st.text_input(
            "Question",
            placeholder="e.g., What was the main conclusion?",
            label_visibility="collapsed"
        )
    
        if st.button("Ask Question", use_container_width=True):
            if question.strip():
                # Add user question to history immediately
                st.session_state.chat_history.append({"role": "user", "content": question})
                
                with st.spinner("Generating answer..."):
                    answer = ask_question(
                        result["rag_chain"],
                        question
                    )
                
                # Add AI answer
                st.session_state.chat_history.append({"role": "ai", "content": answer})
                st.rerun()