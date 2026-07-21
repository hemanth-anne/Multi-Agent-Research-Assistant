import streamlit as st

from graph.research_graph import graph

from memory.chat_memory import (
    initialize_chat,
    add_message,
    get_chat_history,
    clear_chat
)

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🤖",
    layout="wide"
)

# Initialize Session Memory
initialize_chat()

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

with st.sidebar:

    st.title("🤖 Multi-Agent Research")

    st.markdown("---")

    st.markdown("### Workflow")

    st.markdown("""
📋 Planner

⬇

🔍 Search

⬇

📝 Writer

⬇

🧐 Reflection
""")

    st.markdown("---")

    st.markdown("### Technology")

    st.write("• LangGraph")
    st.write("• Ollama")
    st.write("• Tavily")
    st.write("• Streamlit")

    st.markdown("---")

    st.success("Phase 5.1 - Session Memory")

    st.markdown("---")

    if st.button(
        "🗑 Clear Conversation",
        use_container_width=True
    ):
        clear_chat()
        st.rerun()

# -------------------------------------------------
# Header
# -------------------------------------------------

st.title("🤖 Multi-Agent Research Assistant")

st.caption(
    "Powered by LangGraph • Ollama • Tavily • Streamlit"
)

st.write(
    "Research any topic using multiple AI agents."
)

st.divider()

# -------------------------------------------------
# Previous Research History
# -------------------------------------------------

history = get_chat_history()

if history:

    st.subheader("📚 Previous Research")

    for index, chat in enumerate(reversed(history), start=1):

        with st.expander(
            f"Research {len(history)-index+1}: {chat['question']}"
        ):

            st.markdown("### 📋 Research Plan")
            st.markdown(chat["research_plan"])

            st.markdown("### 📝 Final Report")
            st.markdown(chat["final_report"])

            st.markdown("### 🧐 Reflection")
            st.markdown(chat["reflection"])

    st.divider()

# -------------------------------------------------
# Input
# -------------------------------------------------

query = st.text_input(
    "Research Topic",
    placeholder="Example: Tesla AI Strategy"
)

start = st.button(
    "🚀 Start Research",
    type="primary",
    use_container_width=True
)

# -------------------------------------------------
# Run Workflow
# -------------------------------------------------

if start:

    if not query.strip():

        st.warning("Please enter a topic.")
        st.stop()

    state = {

        "user_query": query,

        "research_plan": "",

        "search_results": [],

        "final_report": "",

        "reflection": "",

        "needs_more_research": False,

        "iterations": 0,

        "max_iterations": 2,

        "current_agent": ""

    }

    progress = st.progress(0)

    status = st.empty()

    status.info("📋 Planner Agent")

    progress.progress(15)

    with st.spinner("Running Multi-Agent Workflow..."):

        result = graph.invoke(state)

    # Save conversation
    add_message(query, result)

    progress.progress(100)

    status.success("✅ Workflow Completed")

    st.success("Research Completed!")

    st.divider()

    # -----------------------------
    # Research Plan
    # -----------------------------

    with st.expander(
        "📋 Research Plan",
        expanded=True
    ):

        st.markdown(
            result["research_plan"]
        )

    # -----------------------------
    # Search Results
    # -----------------------------

    with st.expander(
        "🔍 Search Results"
    ):

        for i, item in enumerate(
            result["search_results"],
            start=1
        ):

            st.markdown(f"### Result {i}")

            st.markdown(
                f"**Title:** {item['title']}"
            )

            st.markdown("**Summary:**")

            st.write(item["content"])

            st.markdown("**Source:**")

            st.write(item["url"])

            st.divider()

    # -----------------------------
    # Final Report
    # -----------------------------

    with st.expander(
        "📝 Final Report",
        expanded=True
    ):

        st.markdown(
            result["final_report"]
        )

    # -----------------------------
    # Reflection
    # -----------------------------

    with st.expander(
        "🧐 Reflection"
    ):

        st.markdown(
            result["reflection"]
        )

    st.divider()

    # -----------------------------
    # Download
    # -----------------------------

    st.download_button(
        "⬇ Download Markdown",
        data=result["final_report"],
        file_name="research_report.md",
        mime="text/markdown",
        use_container_width=True
    )