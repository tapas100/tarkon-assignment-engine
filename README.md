# tarkon-assignment-engine

The **Assignment Engine** creates, manages, and adaptively delivers assignments based on curriculum standards, student weakness profiles, and teacher configurations.

---

## Responsibilities

- Generate assignments using AI from curriculum topics and learning objectives
- Adapt difficulty based on weakness profiles (from `tarkon-weakness-detection-engine`)
- Support question types: MCQ, short answer, essay, diagram, problem-solving
- Grade AI-generated answers using rubric evaluation
- Track submission state and deadlines
- Provide assignment analytics for teachers
- Integration with `tarkon-exam-engine` for formal assessments

---

## Tech Stack

| Layer        | Technology                         |
|--------------|------------------------------------|
| Language     | Python 3.12                        |
| Framework    | FastAPI                            |
| LLM Backend  | LiteLLM (assignment generation)    |
| Storage      | PostgreSQL                         |
| Cache        | Redis                              |
| Testing      | pytest                             |

---

## Project Structure

```
src/
  __init__.py
  api.py
  config.py
  generators/
    __init__.py
    question_generator.py
    rubric_generator.py
    adaptive_selector.py
  graders/
    __init__.py
    mcq_grader.py
    short_answer_grader.py
    essay_grader.py
  models/
    __init__.py
    assignment.py
    question.py
    submission.py
    rubric.py
  services/
    __init__.py
    assignment_service.py
    submission_service.py
  db/
    __init__.py
    session.py
    repositories.py
  utils/
    __init__.py
tests/
  test_question_generator.py
  test_graders.py
docs/
Dockerfile
```

---

## API

| Method | Path                            | Description                         |
|--------|---------------------------------|-------------------------------------|
| POST   | `/assignments`                  | Create an assignment                |
| GET    | `/assignments/{id}`             | Get assignment details              |
| POST   | `/assignments/{id}/submit`      | Submit student answers              |
| GET    | `/assignments/{id}/results`     | Get graded results                  |
| POST   | `/generate`                     | AI-generate questions from topic    |
| GET    | `/health`                       | Health check                        |

---

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api:app --reload --port 9007
```

---

## License

MIT
