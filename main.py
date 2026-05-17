from workflows.workflow_engine import WorkflowEngine

if __name__ == "__main__":
    engine = WorkflowEngine()
    result = engine.run("实现用户管理模块")
    print(result)
