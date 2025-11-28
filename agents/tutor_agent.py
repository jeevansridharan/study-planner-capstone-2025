# tutor_agent.py
# TutorAgent: Explains topics and generates quizzes

class TutorAgent:
    def explain_topic(self, topic):
        """
        Returns a simple explanation for the topic.
        """
        return f"{topic} is an important concept. Here is a simple explanation: ..."

    def generate_quiz(self, subject):
        """
        Returns 3 quiz questions for the subject.
        """
        return [
            f"What is a key concept in {subject}?",
            f"Explain the basics of {subject}.",
            f"Give an example related to {subject}."
        ]
