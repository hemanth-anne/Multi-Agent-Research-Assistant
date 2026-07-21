import streamlit as st

from graph.research_graph import graph

from memory.chat_memory import (
    initialize_chat,
    add_message,
    get_chat_history,
    clear_chat
)


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🤖",
    layout="wide"
)

initialize_chat()


# --------------------------------------------------
# Helper Functions
# --------------------------------------------------

def create_state(query: str):

    return {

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


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 Multi-Agent Research")

    st.markdown("---")

    st.subheader("Workflow")

    st.markdown("""
1. 📋 Planner

2. 🔍 Search

3. 📝 Writer

4. 🧐 Reflection
""")

    st.markdown("---")

    st.subheader("Technology")

    st.write("• LangGraph")
    st.write("• Ollama")
    st.write("• Tavily")
    st.write("• Streamlit")

    st.markdown("---")

    st.success("Phase 5.2")

    if st.button(
        "🗑 New Chat",
        use_container_width=True
    ):

        clear_chat()
        st.rerun()


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🤖 Multi-Agent Research Assistant")

st.caption(
    "Powered by LangGraph • Ollama • Tavily • Streamlit"
)

st.divider()


# --------------------------------------------------
# Display Previous Conversations
# --------------------------------------------------

history = get_chat_history()

for chat in history:

    with st.chat_message("user"):

        st.markdown(chat["question"])

    with st.chat_message("assistant"):

        with st.expander("📋 Research Plan"):

            st.markdown(chat["research_plan"])

        with st.expander("🔍 Search Results"):

            for i, item in enumerate(
                chat["search_results"],
                start=1
            ):

                st.markdown(f"### Result {i}")

                st.markdown(
                    f"**Title:** {item['title']}"
                )

                st.write(
                    item["content"]
                )

                st.markdown(
                    f"**Source:** {item['url']}"
                )

                st.divider()

        with st.expander(
            "📝 Final Report",
            expanded=True
        ):

            st.markdown(
                chat["final_report"]
            )

        with st.expander("🧐 Reflection"):

            st.markdown(
                chat["reflection"]
            )


# --------------------------------------------------
# Chat Input
# --------------------------------------------------

query = st.chat_input(
    "Ask me anything..."
)


# --------------------------------------------------
# Run Research
# --------------------------------------------------

if query:

    with st.chat_message("user"):

        st.markdown(query)

    with st.chat_message("assistant"):

        with st.spinner("🔍 Running Multi-Agent Research..."):

            state = create_state(query)

            result = graph.invoke(state)

            add_message(query, result)

        st.success("Research Completed!")

        with st.expander(
            "📋 Research Plan",
            expanded=False
        ):

            st.markdown(
                result["research_plan"]
            )

        with st.expander(
            "🔍 Search Results"
        ):

            for i, item in enumerate(
                result["search_results"],
                start=1
            ):

                st.markdown(
                    f"### Result {i}"
                )

                st.markdown(
                    f"**Title:** {item['title']}"
                )

                st.write(
                    item["content"]
                )

                st.markdown(
                    f"**Source:** {item['url']}"
                )

                st.divider()

        with st.expander(
            "📝 Final Report",
            expanded=True
        ):

            st.markdown(
                result["final_report"]
            )

        with st.expander(
            "🧐 Reflection"
        ):

            st.markdown(
                result["reflection"]
            )

        st.download_button(
            "⬇ Download Report",
            data=result["final_report"],
            file_name="research_report.md",
            mime="text/markdown",
            use_container_width=True
        )

        st.rerun()