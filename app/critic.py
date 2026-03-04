class CriticAgent:
    def __init__(self, config: dict):
        self.config = config

    def review(self, plan: dict) -> dict:
        raise NotImplementedError("Implement critic logic")
