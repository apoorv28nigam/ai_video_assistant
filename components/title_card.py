import streamlit as st


def title_card(title):

    with st.container(border=True):

        st.caption("Meeting")

        st.markdown(f"# {title}")