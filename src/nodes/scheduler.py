from src.clients.zernio_client import (
    get_profile_id_by_name,
    get_account_id_by_platform,
    create_post,
)
from src.graph.state import GraphSchema
from datetime import datetime, timedelta

PROFILE_NAME = "bob"


def scheduler(state: GraphSchema) -> dict:
    profile_id = get_profile_id_by_name(PROFILE_NAME)
    updates: dict = {}

    if not state.get("linkedin_post_url"):
        linkedin_account_id = get_account_id_by_platform(profile_id, "linkedin")
        linkedin_content = f"{state['linkedin_content']}\n\n{' '.join(state['linkedin_hashtags'])}"

        linkedin_result = create_post(
            content=linkedin_content,
            platform_targets=[{"platform": "linkedin", "accountId": linkedin_account_id}],
        )
        updates["linkedin_post_url"] = linkedin_result["post"]["platforms"][0]["platformPostUrl"]
        updates["linkedin_post_id"] = linkedin_result["post"]["platforms"][0]["_id"]

    if not state.get("reddit_post_url"):
        reddit_account_id = get_account_id_by_platform(profile_id, "reddit")
        subreddit = state["reddit_subreddit"].removeprefix("r/")

        reddit_result = create_post(
            content=state["reddit_content"],
            platform_targets=[
                {
                    "platform": "reddit",
                    "accountId": reddit_account_id,
                    "platformSpecificData": {
                        "subreddit": "test",
                        "title": state["reddit_title"],
                    },
                }
            ],
        )

        print(f"reddit_result: {reddit_result}")
        updates["reddit_post_url"] = reddit_result["post"]["platforms"][0]["platformPostUrl"]
        updates["reddit_post_id"] = reddit_result["post"]["platforms"][0]["_id"]

    # compute once, regardless of which platform triggered this run
    updates["scheduled_check_time"] = (datetime.now() + timedelta(seconds=60)).isoformat()

    return updates