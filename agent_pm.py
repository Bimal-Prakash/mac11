from .agent_memory import update_agent

class agent_pm:
    def __init__(self, prompt):
        self.prompt = prompt

    def understand_request(self):
        print("🤖 PM analyzing the prompt...")
        features = self.extract_features()
        user_stories = self.generate_user_stories(features)
        requirements_doc = self.compile_requirements(features, user_stories)
        update_agent("PM Agent", {
            "features": features,
            "user_stories": user_stories,
            "requirements": requirements_doc
        })
        return requirements_doc

    def extract_features(self):
        return ["UI interface", "voice input", "API integration"]

    def generate_user_stories(self, features):
        return [f"As a user, I want {feature} so that it helps me complete my tasks." for feature in features]

    def compile_requirements(self, features, user_stories):
        return {
            "features": features,
            "user_stories": user_stories,
            "priority": "high"
        }