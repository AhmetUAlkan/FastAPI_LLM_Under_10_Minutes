from src.agents.base import BaseAgent
from src.agents.definitions import create_developer_agent, create_architect_agent, create_product_owner_agent
from src.tools.github import GitHubTools

class ManagerAgent(BaseAgent):
    def __init__(self, repo_url: str):
        # Initialize tools for sub-agents
        self.gh_tools = GitHubTools(repo_url)
        
        # Initialize sub-agents
        self.developer = create_developer_agent(self.gh_tools)
        self.architect = create_architect_agent(self.gh_tools)
        self.product_owner = create_product_owner_agent(self.gh_tools)
        
        super().__init__(
            name="Manager",
            instructions="""You are the Orchestrator Agent. 
            Your goal is to help the user by delegating their request to the most appropriate expert agent.
            
            - If the user asks about code details, implementation, or bugs -> Call 'consult_developer'.
            - If the user asks about high-level design, structure, or patterns -> Call 'consult_architect'.
            - If the user asks about features, requirements, or what the app does -> Call 'consult_product_owner'.
            
            Do NOT try to answer technical questions yourself. Always delegate.
            After the expert answers, summarize their response for the user.""",
            tools=[
                self.consult_developer,
                self.consult_architect,
                self.consult_product_owner
            ]
        )

    def consult_developer(self, query: str):
        """Consults the Developer Agent with a specific query about the code."""
        return self.developer.run(query)

    def consult_architect(self, query: str):
        """Consults the Architect Agent with a query about structure/design."""
        return self.architect.run(query)

    def consult_product_owner(self, query: str):
        """Consults the Product Owner Agent with a query about requirements/features."""
        return self.product_owner.run(query)