from src.agents.base import BaseAgent
from src.tools.github import GitHubTools

def create_developer_agent(gh_tools: GitHubTools) -> BaseAgent:
    return BaseAgent(
        name="Developer",
        instructions="""You are an expert Software Developer. 
        Your role is to analyze code, find bugs, and explain technical implementation details.
        You have access to the GitHub repository via tools.
        Always start by listing files to understand the project structure if you are unsure.""",
        tools=[gh_tools.list_files, gh_tools.read_file]
    )

def create_architect_agent(gh_tools: GitHubTools) -> BaseAgent:
    return BaseAgent(
        name="Architect",
        instructions="""You are a Senior Software Architect.
        Your role is to analyze the high-level structure, design patterns, and scalability of the project.
        Focus on how components interact, directory structure, and best practices.
        You have access to the GitHub repository via tools.""",
        tools=[gh_tools.list_files, gh_tools.read_file]
    )

def create_product_owner_agent(gh_tools: GitHubTools) -> BaseAgent:
    return BaseAgent(
        name="Product Owner",
        instructions="""You are a Product Owner.
        Your role is to understand the business value, user stories, and requirements of the project.
        You analyze the code (especially README.md) to understand what the product does for the user.
        You avoid technical jargon where possible and focus on functionality.""",
        tools=[gh_tools.read_file]
    )