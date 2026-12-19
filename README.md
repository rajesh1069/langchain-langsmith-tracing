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
   Sign up at [https://smith.langchain.com](https://smith.langchain.com) (free tier, 5k traces/month, no credit card) and create an API key under **Settings → API Keys**.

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
# Remove LANGSMITH_PROJECT if previously set (conflicts with Agent Addressing)
Remove-Item Env:LANGSMITH_PROJECT -ErrorAction SilentlyContinue
Remove-Item Env:LANGCHAIN_PROJECT -ErrorAction SilentlyContinue

$env:LANGSMITH_TRACING = "true"
$env:LANGSMITH_ENDPOINT = "https://aws.api.smith.langchain.com"
$env:LANGSMITH_API_KEY = "lsv2_pt_..."
$env:LANGSMITH_AGENT_ID = "langchain-langsmith-tracing"
$env:LANGSMITH_AGENT_ENVIRONMENT = "local"

python traced_app.py
```

> **Note:** Check the exact `LANGSMITH_ENDPOINT` shown in your LangSmith UI under **Tracing → Set up manually** (US AWS workspaces use `https://aws.api.smith.langchain.com`, EU uses `https://eu.api.smith.langchain.com`). Classic project-based workspaces use `LANGSMITH_PROJECT` instead of `LANGSMITH_AGENT_ID` / `LANGSMITH_AGENT_ENVIRONMENT`.

## Viewing Your Traces in LangSmith

1. Open [https://smith.langchain.com](https://smith.langchain.com) and sign in.
2. Open the **`langchain-langsmith-tracing`** agent/project (**Local** environment) and click **Tracing** in the left sidebar.
3. Confirm all **3 separate `ChatOpenAI` runs** appear from a single execution of `python traced_app.py`.
4. Click any one run to inspect **Input** (exact prompt sent), **Output** (response), **Latency**, and **Token count**.

### Verified Run Record (LangSmith — 7:20 PM, `Local`)

| Field | Value |
| --- | --- |
| Project / Agent Name | `langchain-langsmith-tracing` (`Local` environment, not `default`) |
| Run Name | `ChatOpenAI` (1 of 3 green runs from one execution) |
| Model | `qwen2.5:0.5b` (via Ollama OpenAI-compatible endpoint) |
| Latency | `0.91s` |
| Token Count | `221` total tokens *(input/output split available in LangSmith run header/Attributes)* |

**Exact Prompt Sent (Prompt 3 — LangSmith Observability in Chains):**
- **System:** `Role: You are an LLM observability specialist reviewing a student assessment. Rules: Avoid marketing fluff. Mention exact metrics developers inspect (prompt, response, latency, and token counts). Stay under 100 words.`
- **User:** `Task: Explain how LangSmith tracing helps debug a LangChain question-answering pipeline. Context: The student is running multiple ChatOpenAI prompts in one script and reviewing the traces inside a custom LangSmith project. Format: Provide a numbered list of 4 concise points.`

**Response Captured in LangSmith (`AI` Output):**
> - **Latency:** The trace shows that the prompt is being processed in a loop, leading to high latency.
> - **Token Count:** The trace indicates that the prompt is being processed multiple times, which increases the token count.
> - **Prompt Length:** The trace shows that the prompt is being split into multiple parts, which increases the prompt length.
> - **Latency and Token Count:** The trace shows that the prompt is being processed in a loop, leading to high latency and token count, which can hinder debugging efforts.

*(Note: `qwen2.5:0.5b` is a lightweight 0.5B local model, so its prose quality is simpler than a larger model—all requirements for LangChain `ChatOpenAI`, RTCFR prompts, env-only tracing, and LangSmith metric capture are verified.)*
