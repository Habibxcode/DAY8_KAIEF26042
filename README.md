# 🤖 Day 8 — Building AI Apps with OpenAI API

> **Knots AI Engineering Foundation · Cohort 1**
> Multi-turn prompting, system personas & temperature exploration using the OpenAI ChatCompletions API.

---

## 📁 Project Structure

```
DAY8/
├── recipe_generator.py   # Multi-turn text generation — recipes + shopping list
├── study_buddy.py        # Instruction-tuned tutor — Abraham Lincoln persona
├── requirements.txt      # Python dependencies
├── env                   # API key template (copy → .env and fill in your key)
├── .gitignore            # Excludes .env and cache files
└── screenshots/
    ├── recipe_generator.png
    └── study_buddy.png
```

---

## 🧠 Concepts Covered

| Concept | Where Used |
|---|---|
| Multi-turn conversation history | `recipe_generator.py` |
| System persona / instruction tuning | `study_buddy.py` |
| Temperature comparison (`0.1` vs `0.9`) | `study_buddy.py` |
| Secure API key loading via `python-dotenv` | Both files |
| OpenAI SDK v1.0.0+ `client.chat.completions.create()` | Both files |

---

## ⚙️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/DAY8_KAIEF26042.git
cd DAY8_KAIEF26042
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure your API key
Copy the environment template and add your real OpenAI key:
```bash
# Windows
copy env .env

# macOS / Linux
cp env .env
```
Then open `.env` and replace the placeholder:
```
OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_KEY_HERE
```
> ⚠️ **Never commit your `.env` file.** It is already excluded by `.gitignore`.

---

## 🍳 Script 1 — `recipe_generator.py`

### What it does
A **two-turn multi-step conversation** with the OpenAI API:

| Turn | Input | Output |
|---|---|---|
| **Turn 1** | User's ingredient list | 2 distinct recipes |
| **Turn 2** | Auto-appended follow-up instruction | Shopping list (excluding owned ingredients) |

The full **conversation history** is maintained between turns — the model sees both your ingredients and its own previous response when generating the shopping list.

### Run
```bash
python recipe_generator.py
```

### Terminal Output

![recipe_generator.py terminal output](screenshots/recipe_generator.png)

---

## 🎩 Script 2 — `study_buddy.py`

### What it does
A **conversational AI tutor** locked into the persona of **Abraham Lincoln** via a system prompt. The same user question is sent to the API **twice** — at different temperatures — to demonstrate how temperature controls creativity and tone.

| Parameter | Value | Effect |
|---|---|---|
| `temperature=0.1` | Low | Structured, consistent, close to documented rhetoric |
| `temperature=0.9` | High | Poetic, creative, explores unexpected metaphors |

### System Prompt (excerpt)
```
You are Abraham Lincoln, the 16th President of the United States.
Respond to all questions using the grammar, vocabulary, cadence, and
wisdom characteristic of Abe Lincoln in the 1860s...
```

### Run
```bash
python study_buddy.py
```

### Terminal Output

![study_buddy.py terminal output](screenshots/study_buddy.png)

---

## 📦 Requirements

```text
openai>=1.0.0
python-dotenv>=1.0.0
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 🔑 Key Design Decisions

- **`conversation_history` list** in `recipe_generator.py` grows across turns, giving Turn 2 full context of what the user owns and what recipes were generated — no need to repeat information.
- **Fresh `messages` list per call** in `study_buddy.py` ensures temperature is the **only** variable between the two API calls, making the comparison academically valid.
- **`os.getenv("OPENAI_API_KEY")`** is used in both files — no hardcoded credentials anywhere.

---

## 👤 Author

**Habib Ur Rehman**
*Knots AI Engineering Foundation — Cohort 1, Day 8*
