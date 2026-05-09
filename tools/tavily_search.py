import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def search_subscription_discounts(tool_name, current_plan):
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return "Tavily API key missing. Online discount search skipped."

    client = TavilyClient(api_key=api_key)

    query = f"""
    latest discounts, startup credits, pricing offers, cheaper alternatives,
    and promotional deals for {tool_name} {current_plan} SaaS subscription
    """

    try:
        response = client.search(
            query=query,
            max_results=5,
            search_depth="basic"
        )

        results = response.get("results", [])

        if not results:
            return "No discount information found online."

        discount_info = []

        for item in results:
            discount_info.append(
                {
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "content": item.get("content", "")
                }
            )

        return discount_info

    except Exception as e:
        return f"Online search failed: {str(e)}"