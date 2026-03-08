import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY"), temperature=0.3)

REPORT_TEMPLATE = """Generate a professional research report in Markdown format with these sections:
# [Title]
## Executive Summary
## Key Findings
## Detailed Analysis
## Implications & Future Directions
## Sources

Use the analysis provided. Be specific, cite sources where relevant."""


def generate_report(state: dict) -> dict:
    sources = "\n".join(
        f"- [{r.get('title')}]({r.get('url')})"
        for r in state.get("search_results", [])
        if r.get("url") and "error" not in r
    )
    response = llm.invoke([
        {"role": "system", "content": REPORT_TEMPLATE},
        {"role": "user", "content": f"Query: {state['query']}\n\nAnalysis:\n{state.get('analysis', '')}\n\nSources:\n{sources}"},
    ])
    return {"report": response.content, "status": "completed"}
