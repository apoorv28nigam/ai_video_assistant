import streamlit as st


def hero():

    st.markdown(
        """
        <div class="hero">

            <h1>AI Video Assistant</h1>

            <p>
            Analyze YouTube videos, generate structured meeting summaries,
            identify action items, extract key decisions and chat with your
            meeting using Retrieval-Augmented Generation.
            </p>

        </div>
        """,
        unsafe_allow_html=True,
    )