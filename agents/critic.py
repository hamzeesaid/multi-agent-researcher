import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"), temperature=0.1)


def critique(state: dict) -> dict:
    response = llm.invoke([
        {"role": "system", "content": "Review the analysis. If it's thorough and addresses the query, say 'approved'. If it needs revision, say 'needs_revision: <reason>'. Be concise."},
        {"role": "user", "content": f"Query: {state['query']}\n\nAnalysis:\n{state.get('analysis', '')}"},
    ])
    return {"critique": response.content, "iteration": state.get("iteration", 0) + 1, "status": "critiqued"}
