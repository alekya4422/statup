from duckduckgo_search import DDGS


def get_live_news_context(sport_name):
    search_query = f"{sport_name} latest tournament results championship winners news 2026"
    retrieved_texts = []

    try:
        with DDGS() as ddgs:
            results = ddgs.text(search_query, max_results=3)
            for index, result in enumerate(results, start=1):
                title = result.get("title", "No title")
                snippet = result.get("body", "No snippet available")
                retrieved_texts.append(f"Web Source {index}: {title}\nSnippet: {snippet}")
    except Exception as exc:
        return f"No recent search engine updates available due to system connectivity. Error: {exc}"

    if not retrieved_texts:
        return "No recent search engine updates available."

    return "\n\n".join(retrieved_texts)
