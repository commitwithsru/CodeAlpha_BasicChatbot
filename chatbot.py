import random
import string
from datetime import datetime

# ---------- Data ----------
REPLIES = {
    ("hello", "hi", "hey"): ["Hi!", "Hello there!", "Hey! Nice to see you."],
    ("how are you", "how are you doing"): ["I'm fine, thanks!", "Doing great, thanks for asking!"],
    ("your name", "who are you"): ["I'm PyBot, a simple Python chatbot."],
    ("thanks", "thank you"): ["You're welcome!", "Happy to help!"],
}

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python programmer wear glasses? Because he couldn't C!",
    "I would tell you a UDP joke, but you might not get it.",
]

FALLBACKS = [
    "Sorry, I don't understand that.",
    "Hmm, I'm not sure about that. Type 'help' to see what I can do.",
    "Could you say that differently?",
]

EXIT_WORDS = {"bye", "exit", "quit"}

HELP_TEXT = (
    "I can: say hello,\n chat about how I'm doing,\n tell the time or date,\n "
    "tell a joke,\n remember your name ('my name is ...'),\n "
    "and calculate ('calc 5 + 3').\n Type 'bye' to exit.\n"
)


# ---------- Helper functions ----------
def clean(text):
    """Lowercase the text and remove punctuation."""
    text = text.lower().strip()
    return text.translate(str.maketrans("", "", string.punctuation))


def calculate(text):
    """Handle messages like: calc 5 + 3"""
    parts = text.split()
    if len(parts) != 4:
        return "Use the format: calc 5 + 3"

    try:
        a = float(parts[1])
        b = float(parts[3])
    except ValueError:
        return "Please enter valid numbers."

    op = parts[2]
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            return "I can't divide by zero!"
        result = a / b
    else:
        return "I only know + - * /"

    return f"Answer: {result:g}"


def get_reply(user_input, memory):
    raw = user_input.lower().strip()
    text = clean(user_input)
    words = text.split()
    padded = f" {text} "

    if raw == "":
        return "Say something, I'm listening!"

    if raw.startswith("calc"):
        return calculate(raw)

    if text == "help":
        return HELP_TEXT

    if "what is my name" in text or "whats my name" in text:
        if "name" in memory:
            return f"Your name is {memory['name']}."
        return "I don't know your name yet. Tell me: 'my name is ...'"

    if "my name is" in text:
        name = text.split("my name is")[-1].strip().title()
        if name:
            memory["name"] = name
            return f"Nice to meet you, {name}!"

    if "time" in words:
        return "The time is " + datetime.now().strftime("%I:%M %p")

    if "date" in words or "today" in words:
        return "Today is " + datetime.now().strftime("%A, %d %B %Y")

    if "joke" in words:
        return random.choice(JOKES)

    for keywords, replies in REPLIES.items():
        for keyword in keywords:
            if f" {keyword} " in padded:
                return random.choice(replies)

    return random.choice(FALLBACKS)


def save_history(history):
    """Append the conversation to a text file."""
    with open("chat_history.txt", "a", encoding="utf-8") as file:
        file.write(f"--- Chat on {datetime.now():%d %b %Y, %I:%M %p} ---\n")
        for line in history:
            file.write(line + "\n")
        file.write("\n")


# ---------- Main loop ----------
def chatbot():
    memory = {}
    history = []

    print("PyBot: Hello! Type 'help' to see what I can do, or 'bye' to exit.")

    while True:
        user_input = input("You: ")
        history.append(f"You: {user_input}")

        if clean(user_input) in EXIT_WORDS:
            name = memory.get("name", "")
            reply = f"Goodbye, {name}!" if name else "Goodbye!"
            print("PyBot:", reply)
            history.append(f"PyBot: {reply}")
            break

        reply = get_reply(user_input, memory)
        print("PyBot:", reply)
        history.append(f"PyBot: {reply}")

    save_history(history)


if __name__ == "__main__":
    chatbot()
