"""LangChain + ChatOpenAI demo with 3 RTCFR-structured prompts.

Uses LangChain's ChatOpenAI against the free local Ollama OpenAI-compatible
endpoint (no OpenAI API key required). Tracing is controlled purely through
environment variables (no tracing code in this file). See README.md.
"""

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

MODEL_NAME = "qwen2.5:0.5b"
OLLAMA_BASE_URL = "http://localhost:11434/v1"

PROMPTS = [
    {
        "title": "Prompt 1 — Text Splitting & Embeddings (RTCFR)",
        "system": (
            "Role: You are a friendly GenAI instructor teaching a Python beginner.\n"
            "Rules: Use plain, jargon-free language. Do not include code blocks. "
            "Keep the total response under 100 words."
        ),
        "user": (
            "Task: Explain why documents are split into chunks before generating embeddings.\n"
            "Context: The learner is studying a LangChain course covering data ingestion, "
            "text splitters, embeddings, and vector stores.\n"
            "Format: Give a 2-sentence explanation followed by 3 short bullet points."
        ),
    },
    {
        "title": "Prompt 2 — Vector Stores: InMemory vs FAISS (RTCFR)",
        "system": (
            "Role: You are a senior ML engineer advising a student on a small RAG prototype.\n"
            "Rules: Be objective and concise. Base every point on practical developer trade-offs. "
            "Keep the response under 120 words."
        ),
        "user": (
            "Task: Compare LangChain's InMemoryVectorStore with FAISS for storing text embeddings.\n"
            "Context: The student has already embedded documents using all-MiniLM-L6-v2 and "
            "wants to decide which store to use locally on Windows.\n"
            "Format: Output a compact Markdown table with columns: Feature, InMemoryVectorStore, FAISS, "
            "followed by a 1-sentence recommendation."
        ),
    },
    {
        "title": "Prompt 3 — LangSmith Observability in Chains (RTCFR)",
        "system": (
            "Role: You are an LLM observability specialist reviewing a student assessment.\n"
            "Rules: Avoid marketing fluff. Mention exact metrics developers inspect "
            "(prompt, response, latency, and token counts). Stay under 100 words."
        ),
        "user": (
            "Task: Explain how LangSmith tracing helps debug a LangChain question-answering pipeline.\n"
            "Context: The student is running multiple ChatOpenAI prompts in one script and "
            "reviewing the traces inside a custom LangSmith project.\n"
            "Format: Provide a numbered list of 4 concise points."
        ),
    },
]


def main() -> None:
    llm = ChatOpenAI(
        model=MODEL_NAME,
        base_url=OLLAMA_BASE_URL,
        api_key="ollama",
        temperature=0.3,
    )

    for index, item in enumerate(PROMPTS, start=1):
        messages = [
            SystemMessage(content=item["system"]),
            HumanMessage(content=item["user"]),
        ]
        response = llm.invoke(messages)

        print(f"\n{'=' * 70}")
        print(f"{index}. {item['title']}")
        print(f"{'=' * 70}")
        print(response.content)


if __name__ == "__main__":
    main()
