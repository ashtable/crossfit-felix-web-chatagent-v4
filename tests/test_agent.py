import unittest
from src.agent import create_agent


class TestAgent(unittest.TestCase):
    def test_create_agent(self):
        """Test that the agent can be created."""
        agent = create_agent()
        self.assertIsNotNone(agent)
