import os
from typing import TypedDict
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph

load_dotenv()


class PostState(TypedDict, total=False):
    """Shared state used by the LinkedIn post generation workflow."""

    input: str
    outline: str
    full_content: str
    summary: str


def _message_text(response) -> str:
    """Normalize an AIMessage response into plain text."""
    content = response.content
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text", ""))
            else:
                parts.append(str(item))
        return "\n".join(part for part in parts if part).strip()
    return str(content)


# Create the model lazily so the Streamlit app can load and show a useful
# configuration error instead of crashing during import.
def _get_llm() -> ChatGoogleGenerativeAI:
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Gemini API key is missing. Add GOOGLE_API_KEY to a .env file "
            "in the project folder or set it in the environment."
        )
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        api_key=api_key,
    )


def analyze_topic(state: PostState) -> dict:
    """Node 1: Understand the user's request and create a post outline."""
    llm = _get_llm()
    prompt = f"""
You are a LinkedIn content strategist.
Analyze the user's request and prepare a clear, useful outline for a LinkedIn post.

User request:
{state["input"]}

Return:
1. The central message
2. The intended reader takeaway
3. A strong opening angle
4. 3-5 main points
5. A suitable closing direction

Do not invent personal achievements, experiences, statistics, or facts.
"""
    response = llm.invoke(prompt)
    return {"outline": _message_text(response)}


def generate_full_content(state: PostState) -> dict:
    """Node 2: Turn the outline into a publish-ready LinkedIn post."""
    llm = _get_llm()
    prompt = f"""
You are an expert LinkedIn ghostwriter.
Write a polished, ready-to-publish LinkedIn post based on the user's request
and the content outline below.

User request:
{state["input"]}

Content outline:
{state["outline"]}

Requirements:
- Start with a compelling but natural hook.
- Use short paragraphs and readable formatting.
- Keep the writing authentic, clear, and professional.
- Preserve the user's intended meaning.
- Do not invent personal experiences, achievements, statistics, or sources.
- End with a meaningful question or call to action when appropriate.
- Include 3-5 relevant hashtags at the end.
- Return only the LinkedIn post, without explaining your writing process.
"""
    response = llm.invoke(prompt)
    return {"full_content": _message_text(response)}


def generate_summary(state: PostState) -> dict:
    """Node 3: Summarize the generated post."""
    llm = _get_llm()
    prompt = f"""
Create a concise summary of this LinkedIn post.
Capture its central message and the main takeaway in 2-4 sentences.

LinkedIn post:
{state["full_content"]}

Return only the summary.
"""
    response = llm.invoke(prompt)
    return {"summary": _message_text(response)}


# Build the same sequential workflow as the supplied notebook:
# input -> full_content -> summary.
builder = StateGraph(PostState)

builder.add_node("input", analyze_topic)
builder.add_node("full_content", generate_full_content)
builder.add_node("summary", generate_summary)

builder.add_edge(START, "input")
builder.add_edge("input", "full_content")
builder.add_edge("full_content", "summary")
builder.add_edge("summary", END)

workflow = builder.compile()
