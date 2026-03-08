import os
from tavily import TavilyClient

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY", ""))


def search(state: dict) -> dict:
    results = []
    for task in state.get("sub_tasks", []):
        try:
            response = client.search(task, max_results=3, include_raw_content=False)
            results.extend([
                {"task": task, "title": r["title"], "url": r["url"], "content": r["content"]}
                for r in response.get("results", [])
            ])
        except Exception as e:
            results.append({"task": task, "error": str(e)})
    return {"search_results": results, "status": "searched"}
