import streamlit as st

def transcript_viewer(transcript: str):
    with st.expander("Show Full Transcript", expanded=False):
        st.markdown(
            f"""
            <div class="transcript-box">
{transcript}
            </div>
            """,
            unsafe_allow_html=True,
        )