from agents.writer import WriterAgent

writer = WriterAgent()

plan = """
Research Tesla AI Strategy
"""

search_results = [

    {
        "title": "Tesla AI",
        "content": "Tesla develops autonomous driving using neural networks.",
        "url": "https://tesla.com"
    },

    {
        "title": "Dojo",
        "content": "Tesla Dojo is used to train AI models.",
        "url": "https://tesla.com/dojo"
    }

]

report = writer.write_report(plan, search_results)

print(report)