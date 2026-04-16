from adk.agent import Agent
from adk.config import STORE_CONFIG


def create_agent() -> Agent:
    """Create the CrossFit Felix chatbot agent."""

    with open("config/instructions.txt", "r") as f:
        instructions = f.read()

    return Agent(
        name="CrossFit Felix Agent",
        instructions=instructions,
        tools=[
            # TODO: Add tools here
        ],
        # TODO: Add model configuration, for example:
        # model_config={"model": "gemini-1.5-flash"}
    )
