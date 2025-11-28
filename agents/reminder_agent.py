# reminder_agent.py
# ReminderAgent: Sends reminders for deadlines

class ReminderAgent:
    def send_reminders(self, deadlines):
        """
        Prints reminders for each deadline.
        """
        for deadline in deadlines:
            print(f"Reminder: {deadline}")
