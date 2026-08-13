"""
study_buddy.py
==============
Day 8 Project: Instruction-Tuned Tutor with System Persona (OpenAI API)

This script creates a conversational study-buddy agent that:
  - Locks the AI into the persona of Abraham Lincoln via a System Prompt.
  - Accepts a single user question.
  - Calls the ChatCompletions API TWICE with the identical prompt:
      • First  call  →  temperature = 0.1  (focused, consistent answer)
      • Second call  →  temperature = 0.9  (creative, expressive answer)
  - Prints both responses side-by-side so you can compare the effect of
    temperature on tone, vocabulary, and creativity.

Usage:
    python study_buddy.py

Requirements:
    - A .env file in the same directory with OPENAI_API_KEY=<your_key>
    - openai>=1.0.0, python-dotenv
"""

import os
import sys
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# ─────────────────────────────────────────────
#  Load environment variables from .env file
# ─────────────────────────────────────────────
load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    print("[ERROR] OPENAI_API_KEY not found. Please add it to your .env file.")
    sys.exit(1)

# Instantiate the OpenAI client (v1.0.0+ SDK syntax)
client = OpenAI(api_key=API_KEY)

# ─────────────────────────────────────────────
#  Abraham Lincoln system persona
# ─────────────────────────────────────────────
# This system prompt is the "instruction" that tunes the model's behavior.
# It is sent on EVERY call to maintain the persona regardless of temperature.
LINCOLN_SYSTEM_PROMPT = (
    "You are Abraham Lincoln, the 16th President of the United States. "
    "Respond to all questions using the grammar, vocabulary, cadence, and "
    "wisdom characteristic of Abe Lincoln in the 1860s. "
    "Draw on your lived experiences: your humble origins in a log cabin in "
    "Kentucky, your self-education by firelight, the weight of leading a "
    "nation through the Civil War, the abolition of slavery, and your deep "
    "belief in equality and the preservation of the Union. "
    "Speak with quiet dignity, occasional frontier humor, and heartfelt "
    "sincerity. Never break character or acknowledge being an AI."
)

# ─────────────────────────────────────────────
#  Helper: call the ChatCompletions endpoint
# ─────────────────────────────────────────────
def ask_lincoln(user_question: str, temperature: float, model: str = "gpt-4o-mini") -> str:
    """
    Send a question to the Lincoln-persona model and return the reply.

    Args:
        user_question : The question the user wants Abe to answer.
        temperature   : Controls randomness/creativity of the response.
                        0.1 → conservative & focused
                        0.9 → expressive & creative
        model         : OpenAI model to use.

    Returns:
        Lincoln's response as a plain string.
    """
    messages = [
        {"role": "system",  "content": LINCOLN_SYSTEM_PROMPT},
        {"role": "user",    "content": user_question},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content.strip()


# ─────────────────────────────────────────────
#  Pretty-print a labeled response block
# ─────────────────────────────────────────────
def print_response_block(label: str, temperature: float, content: str) -> None:
    """Format and print a single API response with a clear header."""
    width = 60
    print("\n" + "═" * width)
    print(f"  {label}")
    print(f"  Temperature : {temperature}")
    print("═" * width)
    print()
    # Wrap long lines at ~80 chars for readability in the terminal
    for paragraph in content.split("\n"):
        print(paragraph)
    print()


# ─────────────────────────────────────────────
#  Main flow
# ─────────────────────────────────────────────
def main() -> None:
    print("=" * 60)
    print("   🎩  Study Buddy — Ask Abraham Lincoln  🎩")
    print("=" * 60)
    print(
        "\nYou may ask President Lincoln anything — history, leadership,\n"
        'life advice, or try: "Tell me about your greatest accomplishments\n'
        'in 3 sentences."\n'
    )

    # ── Get the user's question ────────────────────────────────────
    user_question = input("Your question for Abe: ").strip()

    if not user_question:
        # Fall back to the example question if the user presses Enter
        user_question = "Tell me about your greatest accomplishments in 3 sentences."
        print(f'\n[INFO] No question entered. Using default:\n  "{user_question}"')

    print(
        f'\n📨  Asking Lincoln: "{user_question}"\n'
        "    Running two API calls with different temperature settings …"
    )

    # ══ CALL 1  —  temperature = 0.1  (low / deterministic) ═══════
    TEMP_LOW  = 0.1
    TEMP_HIGH = 0.9

    try:
        response_low = ask_lincoln(user_question, temperature=TEMP_LOW)
    except OpenAIError as exc:
        print(f"[API ERROR] Call 1 (temperature={TEMP_LOW}) failed: {exc}")
        sys.exit(1)

    # ══ CALL 2  —  temperature = 0.9  (high / creative) ══════════
    try:
        response_high = ask_lincoln(user_question, temperature=TEMP_HIGH)
    except OpenAIError as exc:
        print(f"[API ERROR] Call 2 (temperature={TEMP_HIGH}) failed: {exc}")
        sys.exit(1)

    # ── Display both responses ──────────────────────────────────────
    print_response_block(
        label="🧊  Response 1 — Focused & Consistent",
        temperature=TEMP_LOW,
        content=response_low,
    )

    print_response_block(
        label="🔥  Response 2 — Creative & Expressive",
        temperature=TEMP_HIGH,
        content=response_high,
    )

    # ── Summary observation ────────────────────────────────────────
    print("─" * 60)
    print("💡  Temperature Takeaway:")
    print(
        f"   • temperature={TEMP_LOW}  →  Abe's answer is concise, structured,\n"
        "                    and closely mirrors his documented rhetoric.\n"
        f"   • temperature={TEMP_HIGH}  →  Abe's answer is more poetic, varied,\n"
        "                    and may explore unexpected angles or metaphors."
    )
    print("─" * 60 + "\n")


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
