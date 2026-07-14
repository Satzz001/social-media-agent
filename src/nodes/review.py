from langgraph.types import interrupt

from src.graph.state import GraphSchema

MAX_RETRIES = 3


def human_review_gate(state: GraphSchema) -> dict:
    review_payload = {
        "linkedin_content": state["linkedin_content"],
        "linkedin_hashtags": state["linkedin_hashtags"],
        "reddit_title": state["reddit_title"],
        "reddit_content": state["reddit_content"],
        "reddit_subreddit": state["reddit_subreddit"],
    }

    decision = interrupt(review_payload)

    updates: dict = {
        "linkedin_status": decision["linkedin_status"],
        "reddit_status": decision["reddit_status"],
        "linkedin_feedback": decision.get("linkedin_feedback", ""),
        "reddit_feedback": decision.get("reddit_feedback", ""),
    }

    # bump retry counters only for platforms actually sent back for editing
    if decision["linkedin_status"] == "needs_edit":
        updates["linkedin_retry_count"] = state.get("linkedin_retry_count", 0) + 1
    if decision["reddit_status"] == "needs_edit":
        updates["reddit_retry_count"] = state.get("reddit_retry_count", 0) + 1
    
    

    return updates


def route_after_review(state: GraphSchema) -> list[str]:
    next_nodes = []

    if state["linkedin_status"] == "needs_edit":
        if state.get("linkedin_retry_count", 0) < MAX_RETRIES:
            next_nodes.append("linkedin_writer")
        # else: give up editing, silently proceed with last draft — or route to a "flag_for_manual_review" node

    if state["reddit_status"] == "needs_edit":
        if state.get("reddit_retry_count", 0) < MAX_RETRIES:
            next_nodes.append("reddit_writer")

    if state["linkedin_status"] == "approved" and state["reddit_status"] == "approved":
        next_nodes.append("scheduler")
        print("Both posts approved, proceeding to scheduler.")
        
    return next_nodes