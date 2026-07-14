import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from src.graph.state import GraphSchema
from src.graph.schemas import LinkedInPost, RedditPost

llm_openai = ChatOpenAI(
    model_name="gpt-4o-mini",
    temperature=0.7,
    openai_api_base=os.environ.get("OPENROUTER_API_BASE_URL"),
    openai_api_key=os.environ.get("OPENROUTER_API_KEY"),
)


def linkedin_writer(state: GraphSchema) -> dict:
    brief = state["brief"]
    feedback = state.get("linkedin_feedback", "")

    human_message = "This is the brief or title, write the post based on this: {brief}"

    if feedback:
        human_message += (
            "\n\nA previous draft was reviewed and needs revision. "
            "Feedback from the reviewer: {feedback}\n"
            "Please write a new version that addresses this feedback."
        )

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a social media content writer. You will be given a brief "
            "and you will write a LinkedIn post based on that brief. The post "
            "should be professional, engaging, and relevant to the topic. "
            "Include relevant hashtags at the end, e.g. #AI #MachineLearning #DataScience."
        )),
        ("human", human_message),
    ])

    llm_structured = llm_openai.with_structured_output(LinkedInPost)
    chain = prompt | llm_structured

    invoke_args = {"brief": brief}
    if feedback:
        invoke_args["feedback"] = feedback

    resp = chain.invoke(invoke_args)

    return {
        "linkedin_content": resp.content,
        "linkedin_hashtags": resp.hashtags,
    }


def reddit_writer(state: GraphSchema) -> dict:
    brief = state["brief"]
    feedback = state.get("reddit_feedback", "")

    human_message = "This is the brief or title, write the post based on this: {brief}"

    if feedback:
        human_message += (
            "\n\nA previous draft was reviewed and needs revision. "
            "Feedback from the reviewer: {feedback}\n"
            "Please write a new version that addresses this feedback."
        )

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a social media content writer. You will be given a brief "
            "and you will write a Reddit post based on that brief. Reddit posts "
            "need a catchy, honest title (not clickbait) and a body that fits "
            "Reddit's informal, discussion-oriented tone rather than corporate "
            "marketing language. Suggest a relevant subreddit for this content."
        )),
        ("human", human_message),
    ])

    llm_structured = llm_openai.with_structured_output(RedditPost)
    chain = prompt | llm_structured

    invoke_args = {"brief": brief}
    if feedback:
        invoke_args["feedback"] = feedback

    resp = chain.invoke(invoke_args)

    return {
        "reddit_content": resp.content,
        "reddit_title": resp.title,
        "reddit_subreddit": "test",
    }
