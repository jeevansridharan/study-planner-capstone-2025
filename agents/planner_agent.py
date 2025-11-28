# planner_agent.py
# PlannerAgent: Creates study plans

class PlannerAgent:
    def create_study_plan(self, subjects):
        """
        Creates a simple 3-day study plan for given subjects.
        """
        plan = []
        for i, subject in enumerate(subjects, 1):
            plan.append(f"Day {i}: Study {subject}")
        return plan
