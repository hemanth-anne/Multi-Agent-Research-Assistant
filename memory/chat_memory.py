import streamlit as st


def initialize_chat():
    """
    Initialize chat history in Streamlit session state.
    """

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []


def add_message(user_query, result):
    """
    Store a completed conversation.
    """

    st.session_state.chat_history.append(
        {
            "question": user_query,
            "research_plan": result["research_plan"],
            "search_results": result["search_results"],
            "final_report": result["final_report"],
            "reflection": result["reflection"],
        }
    )


def get_chat_history():
    """
    Return the stored conversations.
    """

    return st.session_state.chat_history


def clear_chat():
    """
    Clear the conversation history.
    """

    st.session_state.chat_history = []