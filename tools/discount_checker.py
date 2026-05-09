import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def check_online_discounts(tool_name, vendor_name):
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return {
            "status": "Skipped",
            "summary": "Tavily API key not found. Online discount check skipped.",
            "sources": []
        }

    try:
        client = TavilyClient(api_key=api_key)

        query = (
            f"{tool_name} {vendor_name} SaaS startup discount pricing coupon "
            f"annual billing discount alternatives cheaper plans"
        )

        response = client.search(
            query=query,
            max_results=3,
            search_depth="basic"
        )

        results = response.get("results", [])

        if not results:
            return {
                "status": "No discount found",
                "summary": "No clear online discount or pricing opportunity found.",
                "sources": []
            }

        sources = []
        for item in results:
            sources.append({
                "title": item.get("title", "No title"),
                "url": item.get("url", ""),
                "content": item.get("content", "")
            })

        summary = "Possible pricing, discount, startup offer, or cheaper alternative found online."

        return {
            "status": "Discount Opportunity",
            "summary": summary,
            "sources": sources
        }

    except Exception as e:
        return {
            "status": "Failed",
            "summary": f"Online discount check failed: {str(e)}",
            "sources": []
        }