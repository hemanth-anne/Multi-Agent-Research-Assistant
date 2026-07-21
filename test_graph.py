from graph.research_graph import graph


state = {

    "user_query": "Research Tesla AI Strategy",

    "research_plan": "",

    "search_results": [],

    "final_report": "",

    "reflection": "",

    "needs_more_research": False,

    "iterations": 0,

    "max_iterations": 2

}


print("Invoking Graph...\n")

result = graph.invoke(state)

print("\n================================")
print("FINAL STATE")
print("================================\n")

print(result)