# pyrefly: ignore [missing-import]
import streamlit as st

def insight_cards(action_items, key_decisions, open_questions):
    st.markdown("""
        <style>
            .insight-inner-card {
                background: #F3F4F6;
                border: 1px solid #E5E7EB;
                border-radius: 12px;
                padding: 20px;
                margin-bottom: 16px;
            }
            .insight-header {
                font-weight: 600;
                font-size: 16px;
                color: #111111;
                margin-bottom: 8px;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
        <div class='insight-inner-card'>
            <div class='insight-header'>Action Items</div>
            <div class='text-muted' style='font-size: 14px; line-height: 1.6;'>{action_items}</div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
        <div class='insight-inner-card'>
            <div class='insight-header'>Key Decisions</div>
            <div class='text-muted' style='font-size: 14px; line-height: 1.6;'>{key_decisions}</div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
        <div class='insight-inner-card'>
            <div class='insight-header'>Open Questions</div>
            <div class='text-muted' style='font-size: 14px; line-height: 1.6;'>{open_questions}</div>
        </div>
    """, unsafe_allow_html=True)