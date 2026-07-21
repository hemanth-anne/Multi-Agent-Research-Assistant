from langgraph.graph import StateGraph, START, END

from graph.state import ResearchState

from agents.planner import PlannerAgent
from agents.search_agent import SearchAgent
from agents.writer import WriterAgent
from agents.reflection import ReflectionAgent


planner = PlannerAgent()
searcher = SearchAgent()
writer = WriterAgent()
reflection = ReflectionAgent()


# -------------------------------------------------
# Planner Node
# -------------------------------------------------

def planner_node(state: ResearchState):

    print("\n========== Planner Started ==========")

    state["current_agent"] = "Planner"

    state["research_plan"] = planner.create_plan(
        state["user_query"]
    )

    print("========== Planner Finished ==========")

    return state


# -------------------------------------------------
# Search Node
# -------------------------------------------------

def search_node(state: ResearchState):

    print("\n========== Search Started ==========")

    state["current_agent"] = "Search"

    state["search_results"] = searcher.search(
        state["user_query"]
    )

    print("========== Search Finished ==========")

    return state


# -------------------------------------------------
# Writer Node
# -------------------------------------------------

def writer_node(state: ResearchState):

    print("\n========== Writer Started ==========")

    state["current_agent"] = "Writer"

    state["final_report"] = writer.write_report(
        state["research_plan"],
        state["search_results"]
    )

    print("========== Writer Finished ==========")

    return state


# -------------------------------------------------
# Reflection Node
# -------------------------------------------------

def reflection_node(state: ResearchState):

    print("\n========== Reflection Started ==========")

    state["current_agent"] = "Reflection"

    review = reflection.review(
        state["final_report"]
    )

    state["reflection"] = review

    state["iterations"] += 1

    if (
        "Needs More Research: Yes" in review
        and state["iterations"] < state["max_iterations"]
    ):
        state["needs_more_research"] = True
    else:
        state["needs_more_research"] = False

    print("========== Reflection Finished ==========")

    return state


# -------------------------------------------------
# Conditional Routing
# -------------------------------------------------

def should_continue(state: ResearchState):

    if state["needs_more_research"]:

        print(
            f"\nIteration "
            f"{state['iterations']} of "
            f"{state['max_iterations']}"
        )

        print("More research required.\n")

        return "search"

    print("\nResearch Complete.\n")

    return END


# -------------------------------------------------
# Build LangGraph
# -------------------------------------------------

builder = StateGraph(ResearchState)

builder.add_node("planner", planner_node)
builder.add_node("search", search_node)
builder.add_node("writer", writer_node)
builder.add_node("reflection", reflection_node)

builder.add_edge(START, "planner")
builder.add_edge("planner", "search")
builder.add_edge("search", "writer")
builder.add_edge("writer", "reflection")

builder.add_conditional_edges(
    "reflection",
    should_continue,
    {
        "search": "search",
        END: END
    }
)

graph = builder.compile()