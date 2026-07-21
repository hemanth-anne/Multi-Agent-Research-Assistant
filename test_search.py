from tools.search_tool import SearchTool

search_tool = SearchTool()

results = search_tool.search("Latest Tesla AI news")

print("=" * 80)

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("-" * 80)
    print(f"Title   : {result['title']}")
    print(f"URL     : {result['url']}")
    print(f"Content : {result['content'][:300]}...")