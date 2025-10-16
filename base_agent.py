class Agent:
    """
    Base class for all agents.
    Provides common functionalities like memory and communication.
    """

    def __init__(self, name, description=""):
        """
        Initialize an agent.

        Args:
            name (str): The name of the agent.
            description (str, optional): A brief description of the agent's role. Defaults to "".
        """
        self.name = name
        self.description = description
        self.memory = {}  # Agent's local memory

    def store_in_memory(self, key, value):
        """
        Store information in the agent's memory.

        Args:
            key (str): The key to store the value under.
            value: The value to store.
        """
        self.memory[key] = value

    def retrieve_from_memory(self, key):
        """
        Retrieve information from the agent's memory.

        Args:
            key (str): The key to retrieve the value for.

        Returns:
            The value associated with the key, or None if the key is not found.
        """
        return self.memory.get(key)

    def execute_task(self, task_plan):
        """
        Execute a specific task based on the task plan.
        This method should be overridden by subclasses.

        Args:
            task_plan (dict): A dictionary containing information about the task.

        Returns:
            dict: A dictionary containing the results of the task execution.
        """
        raise NotImplementedError("This method must be implemented by subclasses.")
