from pydantic import BaseModel


class LinkedInPost(BaseModel):
    content: str
    hashtags: list[str] = []


class RedditPost(BaseModel):
    title: str
    content: str
    subreddit: str

class PerformanceReport(BaseModel):
    summary: str
    top_platform: str
    linkedin_insight: str
    reddit_insight: str