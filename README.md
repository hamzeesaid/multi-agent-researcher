# 🤖 Multi-Agent Researcher

An autonomous multi-agent research system that decomposes complex research questions into sub-tasks, delegates to specialized agents, and synthesizes a comprehensive report — powered by LangGraph and Claude/GPT-4.

## 🚀 Features

- **Orchestrator Agent**: Decomposes research queries into sub-tasks
- **Search Agent**: Web search + source validation
- **Analyst Agent**: Synthesizes findings and identifies key insights
- **Critic Agent**: Reviews drafts and requests improvements
- **Report Generator**: Produces structured markdown reports with citations
- **Streaming UI**: Watch agents work in real-time via Next.js frontend

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Agent Framework | LangGraph |
| LLM | Claude claude-sonnet-4-6 / GPT-4o |
| Search | Tavily API |
| Backend | FastAPI + SSE streaming |
| Frontend | Next.js 14, TailwindCSS |
| State | LangGraph StateGraph |

## 📁 Project Structure

```
multi-agent-researcher/
├── agents/
│   ├── orchestrator.py   # Query decomposition
│   ├── searcher.py       # Web search + retrieval
│   ├── analyst.py        # Synthesis agent
│   ├── critic.py         # Review agent
│   └── reporter.py       # Report generation
├── tools/
│   ├── search.py         # Tavily search tool
│   └── scraper.py        # Web content extraction
├── graph.py              # LangGraph workflow definition
├── main.py               # FastAPI server
├── frontend/
│   └── src/
│       ├── app/page.tsx
│       └── components/AgentActivity.tsx
├── requirements.txt
└── .env.example
```

## ⚡ Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

Frontend:
```bash
cd frontend && npm install && npm run dev
```

## 🔑 Environment Variables

```env
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
TAVILY_API_KEY=your_key      # Free tier at tavily.com
```

## 🧠 Agent Workflow

```
User Query
    │
    ▼
[Orchestrator] ──► Sub-tasks: [task1, task2, task3]
    │
    ├──► [Searcher] ──► Raw search results
    │
    ├──► [Analyst] ──► Key findings per sub-task
    │
    ├──► [Critic] ──► Quality review + revision requests
    │
    └──► [Reporter] ──► Final structured report + citations
```

## 📊 Example Output

Input: *"What are the latest breakthroughs in protein folding AI?"*

Output: A structured 1500-word report with:
- Executive summary
- Key findings from 8+ sources
- Technical analysis
- Implications and future directions
- Full citation list

## 📄 License

MIT
