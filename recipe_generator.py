"""
recipe_generator.py
====================
Day 8 Project: Multi-Turn Text Generation with OpenAI API

This script demonstrates a two-turn conversation with the OpenAI ChatCompletions API:
  - Turn 1: Generate 2 distinct recipes from user-provided ingredients.
  - Turn 2: Automatically build on the conversation history to produce a
             shopping list for those recipes, excluding ingredients already owned.

Usage:
    python recipe_generator.py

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
#  Helper: call the ChatCompletions endpoint
# ─────────────────────────────────────────────
def chat(messages: list[dict], model: str = "gpt-4o-mini", temperature: float = 0.7) -> str:
    """
    Send a list of messages to the ChatCompletions API and return the
    assistant's reply as a plain string.

    Args:
        messages    : Full conversation history (list of role/content dicts).
        model       : OpenAI model identifier.
        temperature : Sampling temperature (0 = deterministic, 2 = very random).

    Returns:
        The assistant's text response.
    """
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content.strip()


# ─────────────────────────────────────────────
#  Main conversation flow
# ─────────────────────────────────────────────
def main() -> None:
    print("=" * 60)
    print("       🍳  AI Recipe Generator  🍳")
    print("=" * 60)

    # ── Gather ingredients from the user ──────────────────────────
    print("\nEnter the ingredients you currently have.")
    print("Separate them with commas (e.g.  eggs, milk, flour, butter):\n")
    raw_input = input("Your ingredients: ").strip()

    if not raw_input:
        print("[ERROR] No ingredients provided. Exiting.")
        sys.exit(1)

    ingredients = raw_input  # Keep the raw string for the prompt

    # ── Build the initial system + user messages ───────────────────
    # The system message sets the chef persona for the whole conversation.
    system_message = {
        "role": "system",
        "content": (
            "You are a professional chef with expertise in creating delicious, "
            "practical recipes. You always present recipes clearly with a title, "
            "ingredient list, and numbered step-by-step instructions."
        ),
    }

    turn_1_user_message = {
        "role": "user",
        "content": (
            f"I have the following ingredients: {ingredients}.\n\n"
            "Please generate exactly 2 distinct recipes I can make using these ingredients. "
            "Number each recipe clearly (Recipe 1, Recipe 2)."
        ),
    }

    # Conversation history starts here — grows with each turn
    conversation_history: list[dict] = [system_message, turn_1_user_message]

    # ══ TURN 1 ════════════════════════════════════════════════════
    print("\n" + "─" * 60)
    print("  🔄  Turn 1 — Generating recipes …")
    print("─" * 60)

    try:
        recipes_response = chat(conversation_history)
    except OpenAIError as exc:
        print(f"[API ERROR] Turn 1 failed: {exc}")
        sys.exit(1)

    # Print the recipes
    print("\n📋  Here are your recipes:\n")
    print(recipes_response)

    # Append the assistant's reply to the history so Turn 2 has full context
    conversation_history.append({
        "role": "assistant",
        "content": recipes_response,
    })

    # ══ TURN 2 ════════════════════════════════════════════════════
    # Automatically inject the follow-up instruction — no extra user input needed.
    turn_2_user_message = {
        "role": "user",
        "content": (
            "Produce a shopping list for the generated recipes excluding "
            "the ingredients I already have. "
            "Format the list by recipe, with bullet points for each item needed."
        ),
    }

    conversation_history.append(turn_2_user_message)

    print("\n" + "─" * 60)
    print("  🔄  Turn 2 — Generating shopping list …")
    print("─" * 60)

    try:
        shopping_list_response = chat(conversation_history)
    except OpenAIError as exc:
        print(f"[API ERROR] Turn 2 failed: {exc}")
        sys.exit(1)

    # Print the shopping list
    print("\n🛒  Shopping List (items you still need to buy):\n")
    print(shopping_list_response)

    print("\n" + "=" * 60)
    print("  ✅  Done! Happy cooking!")
    print("=" * 60 + "\n")


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
