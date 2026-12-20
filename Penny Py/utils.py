"""utils.py - user-defined module (Version 2): constants, input checks, mood rules."""
import math

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")

# (upper limit in %, mood, message) - checked from top to bottom
MOOD_TABLE = (
    (50, "Happy", "Great going!"),
    (80, "Okay", "Keep an eye on it."),
    (100.0000001, "Worried", "Slow down!"),
)


def money(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


def read_amount(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print(f"'{raw}' is not a number. Try again.")
            continue
        if not math.isfinite(value) or value <= 0:
            print("Amount must be a number greater than zero.")
            continue
        return value


def read_category():
    while True:
        raw = input("Enter category (Food/Travel/Study/Fun/Other): ").strip().title()
        if raw in CATEGORIES:
            return raw
        print(f"'{raw}' is not a valid category.")


def find_mood(percent):
    for limit, mood, message in MOOD_TABLE:
        if percent < limit:
            return mood, message
    return "Broke", "Piggy is empty!"
