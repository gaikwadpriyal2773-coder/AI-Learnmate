# LearnMate AI

**An AI-powered personalized learning assistant for SDG 4 — Quality Education.**

LearnMate AI is a Streamlit capstone prototype that gives learners a patient AI tutor, curated study notes, auto-scored practice quizzes, and a progress dashboard that turns quiz history into a personal study plan. It works fully offline with a curated content library, and can optionally connect to any OpenAI-compatible model for open-ended tutoring and fresh quiz questions.

## Highlights

- **AI Tutor** — grounded explanations, worked examples, simpler retakes, follow-up suggestions, and personalised "what should I revise next?" guidance.
- **Personalised recommendations** — weak topics, developing topics, and unexplored topics in the learner's selected subjects are prioritised automatically.
- **Curated learning resources** — 18 topics across 6 subjects, each with plain-language notes, key points, a worked example, and hand-picked links.
- **Practice quizzes** — a 90-question bank with easy/medium/hard difficulty, instant scoring, explanations, and optional AI-generated questions.
- **Progress dashboard** — recent average, best score, streaks, score trends, subject comparison, 14-day consistency, and exportable CSV history.
- **Offline-first AI** — the guided tutor and every quiz work without an API key. No key, no account, no email required for the demo.
- **Local persistence** — profiles, quiz attempts, and chat history are stored in SQLite on the machine running the app.

## Pages

| **Page** | **What it does** |
|---|---|
| Home | Daily overview, recommended next topic, quick actions, and personal metrics. |
| AI Tutor | Chat-based explanations with topic grounding and suggested follow-ups. |
| Subjects | Browse all subjects and topics, see mastery, and jump into a mixed quiz. |
| Resources | Concise notes, key points, worked examples, and external study links. |
| Practice quiz | Build a quiz by subject/topic/difficulty, answer it, and review explanations. |
| My progress | Charts, mastery breakdown, study consistency, weak topics, and CSV export. |

## Quick start

**Requirements:** Python 3.11 or newer.

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. Choose **Explore the demo learner** on the welcome screen to try the complete experience with sample progress already filled in.

## Configuration

LearnMate runs in **guided demo mode** by default. To enable live AI, provide an API key through the sidebar **AI settings**, environment variables, or Streamlit secrets.

| **Setting** | **Default** | **Purpose** |
|---|---|---|
| `OPENAI_API_KEY` | *(empty)* | Enables live AI tutoring and AI-generated quizzes. |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | Any OpenAI-compatible endpoint, e.g. OpenRouter or a local server. |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model ID understood by your provider. |
| `LEARNMATE_DB_PATH` | `data/learnmate.db` | Override the SQLite database location. |

For Streamlit Community Cloud, add the same values under **App settings → Secrets**:

```toml
OPENAI_API_KEY = "your-api-key"
OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_MODEL = "gpt-4o-mini"
```

Notes:

- Remote AI endpoints must use HTTPS. Plain HTTP is accepted only for `localhost` / `127.0.0.1`.
- API keys entered in the sidebar stay in the browser session and are never written to the database.
- Never commit `.streamlit/secrets.toml` or a `.env` file — both are ignored by Git.
- The database file is created automatically on first launch and is excluded from Git.

## Content coverage

| **Subject** | **Topics** |
|---|---|
| Mathematics | Linear Equations · Geometry Basics · Probability Basics |
| Physics | Newton's Laws of Motion · Electricity & Ohm's Law · Light & Optics |
| Chemistry | Atomic Structure · Acids, Bases & pH · Chemical Reactions |
| Biology | Cell Structure · Photosynthesis · Human Digestion |
| Computer Science | Python Fundamentals · Data Structures · Databases & SQL |
| English | Grammar & Tenses · Reading Comprehension · Essay Writing |

Each topic includes study notes, a worked example, curated links, and five quiz questions (easy, medium, and hard).

## Project structure

```text
learnmate-ai/
├── app.py                     # Streamlit entry point, sidebar, routing
├── assets/
│   └── style.css              # Full visual theme and responsive layout
├── learnmate/
│   ├── ai.py                  # OpenAI-compatible chat adapter with friendly errors
│   ├── config.py              # App constants, paths, secrets/env helpers
│   ├── content.py             # Subjects, topics, notes, resources, question bank
│   ├── database.py            # SQLite schema and Store repository
│   ├── progress.py            # Mastery, streaks, trends, recommendations
│   ├── quizzes.py             # Quiz assembly, AI validation, scoring
│   ├── tutor.py               # Retrieval, guided answers, live AI orchestration
│   ├── ui.py                  # Shared HTML helpers, charts, navigation
│   └── views/                 # One module per page
├── tests/                     # 43 unit and end-to-end tests
├── data/                      # Local SQLite database (created at runtime)
├── .streamlit/
│   └── config.toml            # Theme and server defaults
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

The suite covers content integrity, database behaviour, quiz scoring and validation, tutor fallbacks, progress calculations, AI error handling, and a Streamlit AppTest boot/navigation smoke test.

## Deploy to Streamlit Community Cloud

1. Upload this folder to a GitHub repository.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and choose **New app**.
3. Select the repository, branch, and `app.py` as the entry point.
4. (Optional) Add AI credentials under **Advanced settings → Secrets** using the TOML snippet above.
5. Deploy.

On Streamlit Community Cloud the filesystem is ephemeral, so the SQLite database resets when the app restarts or redeploys. That is acceptable for a demo; for persistent multi-user data, point the app at an external database.

## Privacy and limitations

- This is an educational prototype, not an authenticated product. Profiles are local, unverified, and visible to anyone using the same browser session.
- Do not enter sensitive personal information.
- Guided mode is strongest on the 18 curated topics; arbitrary open-ended questions are best served with live AI configured.
- AI-generated quizzes are validated for structure and answer integrity, with automatic fallback to the curated bank if a response is malformed.
- Streamlit Community Cloud's ephemeral storage means demo progress is not guaranteed across restarts.

## SD4 framing

SDG 4 calls for inclusive, equitable, quality education and lifelong learning opportunities for all. LearnMate AI demonstrates how a low-cost, accessible tutor can personalise explanations, give every learner immediate practice with feedback, and surface what to study next — without requiring a paid subscription, a powerful device, or a live AI key.

Tech stack

Python · Streamlit · SQLite · pandas · Plotly · requests
Built as an AI Capstone Project prototype. Content is curated for demonstration purposes.
