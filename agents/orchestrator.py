import json
import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY"), temperature=0.1)

PROMPT = """You are a research orchestrator. Break down the research query into 3-5 specific sub-tasks.
Return a JSON array of sub-task strings. No markdown, just JSON array."""


def orchestrate(state: dict) -> dict:
    response = llm.invoke([
        {"role": "system", "content": PROMPT},
        {"role": "user", "content": f"Research query: {state['query']}"},
    ])
    try:
        sub_tasks = json.loads(response.content)
    except Exception:
        sub_tasks = [state["query"]]
    return {"sub_tasks": sub_tasks, "status": "orchestrated", "iteration": 0}
