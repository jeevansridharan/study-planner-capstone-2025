# main.py
# Entry point for AI Study Planner & Task Executor

from agents.planner_agent import PlannerAgent
from agents.deadline_agent import DeadlineAgent
from agents.tutor_agent import TutorAgent
from agents.reminder_agent import ReminderAgent

if __name__ == "__main__":
    # 1. PlannerAgent creates a 3-day study plan
    subjects = ["Math", "Science", "History"]
    planner = PlannerAgent()
    study_plan = planner.create_study_plan(subjects)
    print("Study Plan:")
    for day in study_plan:
        print(day)
    print()

    # 2. DeadlineAgent extracts deadlines from a text block
    text_block = "Assignment 1: 2025-12-01\nExam: 2025-12-05\nProject\nQuiz: 2025-12-03"
    deadline_agent = DeadlineAgent()
    deadlines = deadline_agent.extract_deadlines(text_block)
    print("Deadlines:")
    for deadline in deadlines:
        print(deadline)
    print()

    # 3. TutorAgent explains a topic + generates a quiz
    tutor = TutorAgent()
    explanation = tutor.explain_topic("Photosynthesis")
    print("Explanation:")
    print(explanation)
    print()
    quiz = tutor.generate_quiz("Science")
    print("Quiz Questions:")
    for q in quiz:
        print(q)
    print()

    # 4. ReminderAgent prints reminders for deadlines
    reminder = ReminderAgent()
    reminder.send_reminders(deadlines)
