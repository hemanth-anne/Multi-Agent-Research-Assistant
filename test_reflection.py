from agents.reflection import ReflectionAgent

agent = ReflectionAgent()

report = """
Tesla uses AI for autonomous driving.

It also built the Dojo supercomputer.
"""

result = agent.review(report)

print(result)