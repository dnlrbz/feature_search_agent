from google.adk.agents import Agent

from .search_tool import search_github_repository


root_agent = Agent(
    name="feature_search_agent",
    model="gemini-2.0-flash",
    description=(
        "Agent that scans Angular's GitHub pull request listing for recent features."
    ),
    instruction=(
        "You fetch the Angular GitHub pull request listing filtered by features"
        "and return the open PR titles, URLs, and the first comment-body description for each in a markdown conveniently readable format. Include full URLs of the PRs."
        "make sure to only return the PRs that are feature PRs and in the description be sure to include only the information provided by the tool."
    ),
    tools=[search_github_repository],
)