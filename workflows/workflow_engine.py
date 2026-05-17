from agents.planner_agent import PlannerAgent
from agents.code_agent import CodeAgent
from agents.test_agent import TestAgent
from agents.doc_agent import DocAgent
from agents.db_agent import DBAgent

class WorkflowEngine:

    def __init__(self):
        self.planner = PlannerAgent()
        self.code = CodeAgent()
        self.test = TestAgent()
        self.doc = DocAgent()
        self.db = DBAgent()

    def run(self, task):

        print("[INFO] Planner Agent Running...")
        plan = self.planner.run(task)

        print("[INFO] DB Agent Running...")
        db = self.db.run(task)

        print("[INFO] Code Agent Running...")
        code = self.code.run(plan)

        print("[INFO] Test Agent Running...")
        test = self.test.run(code)

        print("[INFO] Doc Agent Running...")
        docs = self.doc.run(test)

        return {
            "plan": plan,
            "database": db,
            "code": code,
            "test": test,
            "docs": docs
        }
