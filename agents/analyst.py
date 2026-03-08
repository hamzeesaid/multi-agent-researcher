import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY"), temperature=0.2)


def analyze(state: dict) -> dict:
    context = "\n\n".join(
        f"[{r.get('title', 'Source')}] ({r.get('url', '')})\n{r.get('content', '')}"
        for r in state.get("search_results", [])
        if "error" not in r
    )
    critique_note = f"\n\nPrevious critique to address: {state['critique']}" if state.get("critique") else ""

    response = llm.invoke([
        {"role": "system", "content": "You are a research analyst. Synthesize the search results into a coherent, well-structured analysis addressing the original research query."},
        {"role": "user", "content": f"Query: {state['query']}\n\nSearch Results:\n{context[:6000]}{critique_note}"},
    ])
    return {"analysis": response.content, "status": "analyzed"}
