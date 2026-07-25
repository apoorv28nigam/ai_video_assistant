import streamlit as st


def input_section():

    left, right = st.columns([4, 1])

    with left:

        source = st.text_input(
            "Video URL or Local File",
            placeholder="https://youtube.com/watch?v=..."
        )

    with right:

        language = st.selectbox(
            "Language",
            [
                "english",
                "hinglish"
            ]
        )

    analyze = st.button(
        "Analyze Video",
        use_container_width=True
    )

    return source, language, analyze