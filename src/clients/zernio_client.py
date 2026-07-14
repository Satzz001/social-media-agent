"""
Zernio API client — thin wrapper around the unified social media posting API.
Every function here has already been tested manually in notebooks/01_zernio_explore.ipynb
before being moved here.
"""
import requests
from config.settings import ZERNIO

HEADERS = {
    "Authorization": f"Bearer {ZERNIO.api_key}",
    "Content-Type": "application/json",
}


def get_profiles() -> list[dict]:
    """Fetch all profiles under this Zernio account."""
    resp = requests.get(f"{ZERNIO.base_url}/profiles", headers=HEADERS, timeout=10)
    resp.raise_for_status()
    return resp.json()["profiles"]


def get_profile_id_by_name(name: str) -> str:
    """Look up a profile's _id by its name (safer than trusting list order)."""
    profiles = get_profiles()
    return next(p["_id"] for p in profiles if p["name"] == name)


def get_accounts(profile_id: str) -> list[dict]:
    """Fetch all connected platform accounts for a given profile."""
    resp = requests.get(
        f"{ZERNIO.base_url}/accounts",
        headers=HEADERS,
        params={"profileId": profile_id},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()["accounts"]


def get_account_id_by_platform(profile_id: str, platform: str) -> str:
    """Look up a connected account's _id by platform name (e.g. 'reddit', 'linkedin')."""
    accounts = get_accounts(profile_id)
    return next(a["_id"] for a in accounts if a["platform"] == platform)


def create_post(content: str, platform_targets: list[dict], publish_now: bool = True) -> dict:
    """
    Post content to one or more connected platform accounts.

    platform_targets example:
        [{"platform": "reddit", "accountId": "...", "subreddit": "test"}]
    """
    resp = requests.post(
        f"{ZERNIO.base_url}/posts",
        headers=HEADERS,
        json={
            "content": content,
            "platforms": platform_targets,
            "publishNow": publish_now,
        },
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()


def get_post_analytics(post_id: str) -> dict | None:
    """Fetch analytics for a single post. Returns None if not yet synced (202)."""
    resp = requests.get(
        f"{ZERNIO.base_url}/analytics",
        headers=HEADERS,
        params={"postId": post_id},
        timeout=20,
    )
    if resp.status_code == 202:
        return None
    resp.raise_for_status()
    return resp.json()