import streamlit as st


def summary_card(summary):

    with st.container(border=True):

        st.subheader("Summary")

        st.markdown(summary)