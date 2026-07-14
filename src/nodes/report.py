# src/nodes/report.py

from langchain_core.prompts import ChatPromptTemplate
from src.graph.state import GraphSchema
from src.graph.schemas import PerformanceReport
from src.nodes.writers import llm_openai

def generate_report(state: GraphSchema) -> dict:
    metrics = state["metrics"]

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a social media performance analyst. Given engagement metrics "
            "for a LinkedIn post and a Reddit post from the same content brief, "
            "write a short, clear performance report. Identify which platform "
            "performed better and why, based on the actual numbers provided."
        )),
        ("human", (
            "LinkedIn metrics: {linkedin_metrics}\n"
            "Reddit metrics: {reddit_metrics}\n"
            "LinkedIn post URL: {linkedin_url}\n"
            "Reddit post URL: {reddit_url}"
        )),
    ])

    llm_structured = llm_openai.with_structured_output(PerformanceReport)
    chain = prompt | llm_structured

    resp = chain.invoke({
        "linkedin_metrics": metrics.get("linkedin") or "No data available yet",
        "reddit_metrics": metrics.get("reddit") or "No data available yet",
        "linkedin_url": state["linkedin_post_url"],
        "reddit_url": state["reddit_post_url"],
    })

    report_text = (
        f"{resp.summary}\n\n"
        f"Top performing platform: {resp.top_platform}\n\n"
        f"LinkedIn: {resp.linkedin_insight}\n"
        f"Reddit: {resp.reddit_insight}"
    )

    return {"report": report_text}