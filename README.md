# 🏛️ AthenaCore — Collaborative Multi-Agent Research System

A think-tank-style AI research platform where 4 specialized agents share persistent memory on strategic topics. Agents read from and write to a shared log, building cumulative, structured analysis over time.

---

## 🤖 Agent Team

| Agent | Role | Output |
|---|---|---|
| 🔬 Research Agent | Answers research questions with factual depth | Background findings, data points, evidence |
| 📝 Summarizer Agent | Synthesizes the shared log into structured bullets | Key Facts, Emerging Themes, Open Questions |
| 😈 Devil's Advocate | Challenges assumptions and surfaces risks | Challenged Claims, Counterarguments, Blind Spots, Risk Flags |
| 💡 Insight Agent | Extracts strategic value from the full discussion | Strategic Insights, Recommendations, Watch List |

---

## 🧠 System Architecture

```
User Input (Topic + Query)
         │
         ▼
   ┌─────────────┐
   │ Orchestrator│ — routes to agent(s)
   └──────┬──────┘
          │
   ┌──────▼──────────────────────────────────┐
   │         Shared Topic Memory (TinyDB)     │
   │  log: [{agent, content, timestamp}, ...] │
   └──────┬──────────────────────────────────┘
          │ injected as context into each agent
          ▼
   ┌──────────────┐
   │  LLaMA 2 /   │ ← Ollama
   │   Mistral    │
   └──────┬───────┘
          │
   Agent output → appended back to shared log
```

---

## 🧠 Tech Stack

| Layer      | Technology                       |
|------------|----------------------------------|
| LLM        | LLaMA 2 or Mistral (via Ollama)  |
| Memory     | TinyDB (JSON flat-file)          |
| Frontend   | Streamlit                        |
| Language   | Python 3.10+                     |

---

## 📁 Project Structure

```
athenacore-multiagent/
│
├── agents/
│   ├── __init__.py
│   ├── base.py               # Shared: LLM call, TinyDB, logging, context builder
│   ├── research_agent.py     # Factual research with memory awareness
│   ├── summarizer_agent.py   # Structured synthesis of shared log
│   ├── devil_agent.py        # Critical challenge under 4 headings
│   └── insight_agent.py      # Strategic takeaways + recommendations
│
├── memory/
│   └── memory_store.json     # Persistent shared memory (gitignored)
│
├── orchestrator.py           # Single-agent routing + full team workflow
├── frontend.py               # Streamlit UI with tabs, live progress, download
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone and Set Up

```bash
git clone https://github.com/yourusername/athenacore-multiagent.git
cd athenacore-multiagent
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### 2. Pull a Model

```bash
ollama pull llama2     # Default
ollama pull mistral    # Faster alternative
```

### 3. Run

```bash
streamlit run frontend.py
```

---

## ✅ Features

- **Single-agent mode** — run any one agent independently
- **Full team workflow** — Research → Summarize → Challenge → Insight in one click
- **Live agent progress** tracker during full-team runs
- **Shared memory log** — all agents read from and write to the same topic log
- **Timestamped entries** — every contribution tagged with date and time
- **Context windowing** — last 12 entries injected per agent call (prevents token overflow)
- **Memory log viewer** — browse all contributions by agent in the Log tab
- **Full report download** — all 4 agent outputs bundled into one `.txt` file
- **Topic deletion** from the sidebar
- **Model switcher** — all agents share the same selected model

---

## 🔧 Extending AthenaCore

| Enhancement | How |
|---|---|
| Semantic memory search | Replace TinyDB with ChromaDB + embeddings |
| Parallel agent runs | Use `asyncio` to run Summarizer + Devil concurrently |
| LangGraph workflow | Wrap each agent as a stateful LangGraph node |
| Add a new agent | Create `agents/new_agent.py`, add to `orchestrator.py` and `frontend.py` |
| Multi-team topics | Add a `team_id` field to TinyDB records |

---

## 🛠️ Troubleshooting

| Issue | Fix |
|---|---|
| Ollama not connecting | Run `ollama serve` |
| Model not found | Run `ollama pull llama2` or `ollama pull mistral` |
| Agents ignore prior work | Context is capped at 12 entries — increase `MAX_CONTEXT_ENTRIES` in `base.py` |
| Memory not persisting | Ensure `memory/memory_store.json` exists |
