from .agent_memory import update_agent
from .base_agent import Agent
import logging

class UIDesigner(Agent):
    """Designs user interface components."""

    def __init__(self, name="UI Designer", description="Designs user interface components"):
        super().__init__(name, description)
        self.logger = logging.getLogger(__name__)

    def create_ui(self, task_plan):
        """Creates a user interface based on the task plan."""
        self.logger.info("Designing UI...")
        ui_layout = {
            "pages": ["Home", "Chat", "Settings"],
            "components": ["Button", "TextInput", "Card"]
        }
        update_agent("UI Agent", {"ui": ui_layout})
        self.logger.info("UI design complete.")
        return {"ui": ui_layout}