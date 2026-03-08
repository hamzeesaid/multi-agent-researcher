import json
import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sse_starlette.sse import EventSourceResponse
from graph import research_graph

app = FastAPI(title="Multi-Agent Researcher", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class ResearchRequest(BaseModel):
    query: str


@app.post("/api/research")
async def research(req: ResearchRequest):
    result = await asyncio.to_thread(
        research_graph.invoke,
        {"query": req.query, "search_results": [], "iteration": 0}
    )
    return {"query": req.query, "report": result["report"], "status": result["status"]}


@app.post("/api/research/stream")
async def research_stream(req: ResearchRequest):
    async def generate():
        for event in research_graph.stream(
            {"query": req.query, "search_results": [], "iteration": 0}
        ):
            for node_name, node_output in event.items():
                yield {"data": json.dumps({"node": node_name, "status": node_output.get("status", "")})}
        yield {"data": json.dumps({"done": True})}

    return EventSourceResponse(generate())


@app.get("/health")
def health():
    return {"status": "ok"}
