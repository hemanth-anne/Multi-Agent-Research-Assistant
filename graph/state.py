from typing import TypedDict


class ResearchState(TypedDict):

    user_query: str

    research_plan: str

    search_results: list

    final_report: str

    reflection: str

    needs_more_research: bool

    iterations: int

    max_iterations: int

    current_agent: str