# AI Study Planner & Task Executor (Multi-Agent Learning Assistant)

## Concierge Agents Track – Google Agents Intensive Capstone 2025

---

### 🎯 1. Problem Statement

Students often struggle to plan study schedules, track deadlines, and stay consistent. Manual planning is time-consuming and inefficient.

**Goal:**

Create a smart multi-agent system that automatically plans study schedules, checks deadlines, explains topics, and reminds users.

---

### 🤖 2. Solution: Multi-Agent Architecture

This project uses Google ADK to build a 4-agent learning assistant:

1. **Planner Agent**
   - Creates daily/weekly study plans
   - Breaks topics into smaller tasks
   - Assigns priorities

2. **Deadline Checker Agent**
   - Reads PDFs/webpages
   - Extracts assignment/exam dates
   - Updates calendar

3. **Tutor Agent**
   - Explains topics
   - Generates quizzes
   - Provides step-by-step answers

4. **Reminder Agent**
   - Long-running agent
   - Sends reminders before deadlines
   - Tracks progress with memory

---

### 🧠 3. ADK Concepts Used
| Concept             | How It’s Used                |
|---------------------|-----------------------------|
| Multi-agent system  | Four coordinated agents      |
| Sequential agents   | Plan → Tutor → Reminder      |
| Tools               | Search, PDF reader, Calendar |
| Memory              | Stores user progress/tasks   |
| Long-running tasks  | Reminder Agent               |

---

### 🏗 4. Architecture Diagram
```
                +---------------------+
                |   Planner Agent     |
                |  (Creates Schedule) |
                +----------+----------+
                           |
                           v
                +----------------------+
                | Deadline Checker     |
                | (Extracts Dates)     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |     Tutor Agent      |
                | (Explains + Quizzes) |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |  Reminder Agent      |
                | (Long-running Tasks) |
                +----------------------+
```

---

### 🗂️ 5. Project Structure
```
ai-study-planner-agent/
│
├── main.py
├── requirements.txt
├── README.md
│
├── agents/
│   ├── planner_agent.py
│   ├── deadline_agent.py
│   ├── tutor_agent.py
│   └── reminder_agent.py
│
└── tools/
    ├── pdf_reader_tool.py
    ├── calendar_tool.py
    └── search_tool.py
```

---

### 🚀 6. How to Run
```bash
pip install -r requirements.txt
python main.py
```

---

### 🎁 7. Features
- Study schedule generation
- Deadline extraction from documents/webpages
- Automatic reminders
- AI-based explanations
- Quiz generation
- Memory of user progress

---

### 📄 8. License
MIT
