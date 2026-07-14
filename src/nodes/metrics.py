from src.clients.zernio_client import get_post_analytics
from src.graph.state import GraphSchema


def poll_metrics(state: GraphSchema) -> dict:
    linkedin_data = get_post_analytics(state["linkedin_post_id"])
    reddit_data = get_post_analytics(state["reddit_post_id"])

    return {
        "metrics": {
            "linkedin": linkedin_data,
            "reddit": reddit_data,
        }
    }