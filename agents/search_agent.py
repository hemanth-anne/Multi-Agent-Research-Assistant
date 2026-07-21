from tools.search_tool import SearchTool


class SearchAgent:

    def __init__(self):

        print("Initializing Search Agent...")

        self.search_tool = SearchTool()

        print("Search Agent Ready.\n")

    def search(self, query: str):

        print("===== Search Started =====")

        results = self.search_tool.search(query)

        print(f"Retrieved {len(results)} search results.")

        print("===== Search Finished =====\n")

        return results