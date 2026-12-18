# LangChain + LangSmith Tracing Assessment

Single-file LangChain application (`traced_app.py`) that sends 3 **RTCFR**-structured prompts to **`ChatOpenAI`** (backed by free local **Ollama** `qwen2.5:0.5b` — no paid OpenAI API key needed) and enables **LangSmith tracing purely via environment variables** (zero tracing code inside the script).

## Project Structure

```text
langchain-langsmith-tracing/
├── traced_app.py       # Single application file (no tracing code)
├── requirements.txt    # Python dependencies
├── .env.example        # Sample environment variable names (no real keys)
├── .gitignore
└── README.md
```

## Prompt Design (RTCFR Method)

Each prompt follows the **RTCFR** framework:

- **R**ole — Who the model should act as (`SystemMessage`)
- **T**ask — What the model must do (`HumanMessage`)
- **C**ontext — Background about the learner and LangChain course topics (`HumanMessage`)
- **F**ormat — Exact output shape (`HumanMessage`)
- **R**ules — Constraints on tone, length, and exclusions (`SystemMessage`)

The 3 prompts cover:
1. Text Splitting & Embeddings
2. Vector Stores (`InMemoryVectorStore` vs `FAISS`)
3. LangSmith Observability in Chains

## Prerequisites (100% Free)

1. **Ollama (local LLM, no API key needed):**
   ```powershell
   ollama pull qwen2.5:0.5b
   ```
   `traced_app.py` connects LangChain's `ChatOpenAI` to `http://localhost:11434/v1` using `api_key="ollama"`.
2. **LangSmith free Developer account:**
   Sign up at [https://smith.langchain.com](https://smith.langchain.com) (free tier, no credit card) and create an API key under **Settings → API Keys**.

## Setup

```powershell
# Using Python 3.12–3.14
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configure Environment Variables & Run

Set the LangSmith tracing variables in PowerShell **before** running the script. Tracing is turned on **only** through these environment variables — there is no tracing code in `traced_app.py`.

```powershell
$env:LANGSMITH_TRACING = "true"
$env:LANGSMITH_API_KEY = "lsv2_pt_..."
$env:LANGSMITH_PROJECT = "langchain-langsmith-tracing"

python traced_app.py
```

> **Note:** Setting `LANGSMITH_PROJECT` routes all 3 runs into the **`langchain-langsmith-tracing`** project instead of `"default"`. (If your LangSmith account is in the EU region, also set `$env:LANGSMITH_ENDPOINT = "https://eu.api.smith.langchain.com"`.)

## Viewing Your Traces in LangSmith

1. Open [https://smith.langchain.com](https://smith.langchain.com) and sign in.
2. In the left sidebar, click **Tracing Projects** and open **`langchain-langsmith-tracing`**.
3. You should see **3 separate `ChatOpenAI` runs** from your single execution of `python traced_app.py`.
4. Click any one run to inspect:
   - **Input** — exact `SystemMessage` and `HumanMessage` sent
   - **Output** — exact model response returned
   - **Latency** — total duration shown at the top of the run view
   - **Tokens** — input, output, and total token counts shown at the top of the run view

### Sample Run Record (fill in after running)

| Field | Value |
| --- | --- |
| Project Name | `langchain-langsmith-tracing` |
| Run Name | `ChatOpenAI` |
| Model | `qwen2.5:0.5b` (via Ollama OpenAI-compatible endpoint) |
| Exact Prompt Sent | *(paste System + Human messages from LangSmith Input tab)* |
| Response | *(paste text from LangSmith Output tab)* |
| Latency | *(e.g. `1.24s`)* |
| Input / Output / Total Tokens | *(e.g. `92 / 84 / 176`)* |
