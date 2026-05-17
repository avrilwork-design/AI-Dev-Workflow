class PlannerAgent:
    def run(self, task):
        return {
            "task": task,
            "steps": [
                "Analyze requirement",
                "Generate API",
                "Generate tests",
                "Generate docs"
            ]
        }
