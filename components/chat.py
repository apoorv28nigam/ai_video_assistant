import streamlit as st


def render_chat(messages=None):
    """
    Render chat interface for Video AI Assistant.

    Args:
        messages: List of dictionaries:
                  [
                    {"role": "user", "content": "question"},
                    {"role": "assistant", "content": "answer"}
                  ]

    Returns:
        user_input: latest user message
    """

    st.markdown(
        """
        <div class="chat-header">
            <h2>💬 Ask Anything About This Video</h2>
            <p>
                Chat with your AI assistant using the video knowledge base.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


    # Display previous conversation
    if messages:

        for msg in messages:

            if msg["role"] == "user":

                st.markdown(
                    f"""
                    <div class="user-message">
                        👤 <b>You</b><br>
                        {msg["content"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )


            else:

                st.markdown(
                    f"""
                    <div class="ai-message">
                        🤖 <b>AI Assistant</b><br>
                        {msg["content"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )


    st.markdown("---")


    # Input box
    user_input = st.chat_input(
        "Ask something about the video..."
    )


    return user_input