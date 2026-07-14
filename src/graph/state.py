from typing import TypedDict, Literal


class GraphSchema(TypedDict):
    # --- input ---
    brief: str

    # --- linkedin writer output ---
    linkedin_content: str
    linkedin_hashtags: list[str]

    # --- reddit writer output ---
    reddit_title: str
    reddit_content: str
    reddit_subreddit: str

    # --- human review state (per-platform, independent) ---
    linkedin_status: Literal["pending", "approved", "needs_edit"]
    reddit_status: Literal["pending", "approved", "needs_edit"]
    linkedin_feedback: str
    reddit_feedback: str

    # --- retry guard, prevents infinite edit loops ---
    linkedin_retry_count: int
    reddit_retry_count: int

    # --- scheduler output (filled in later, once you build that node) ---
    linkedin_post_url: str
    reddit_post_url: str
    linkedin_post_id: str
    reddit_post_id: str

    # --- metrics + report (filled in later) ---
    metrics: dict
    report: str
