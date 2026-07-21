from tavily import TavilyClient
from config.settings import TAVILY_API_KEY


class SearchTool:

    def __init__(self):

        print("Initializing Tavily Search Tool...")

        self.client = TavilyClient(
            api_key=TAVILY_API_KEY
        )

        print("Search Tool Ready.\n")

    def search(
        self,
        query: str,
        max_results: int = 3
    ):

        print(f"Searching for: {query}")

        try:

            response = self.client.search(
                query=query,
                max_results=max_results,
                search_depth="advanced"
            )

            cleaned_results = []

            for result in response.get("results", []):

                cleaned_results.append(
                    {
                        "title": result.get("title", ""),
                        "url": result.get("url", ""),
                        "content": result.get("content", "")[:700]
                    }
                )

            print(f"Retrieved {len(cleaned_results)} results.\n")

            return cleaned_results

        except Exception as e:

            print(f"Search Error: {e}")

            return []