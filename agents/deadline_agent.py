# deadline_agent.py
# DeadlineAgent: Extracts deadlines from text

class DeadlineAgent:
    def extract_deadlines(self, text):
        """
        Returns lines containing ':' (assumed to be deadlines).
        """
        lines = text.splitlines()
        deadlines = [line for line in lines if ':' in line]
        return deadlines
