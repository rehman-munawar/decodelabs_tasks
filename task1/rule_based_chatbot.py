"""
Task 1 - Rule-Based AI Chatbot
DecodeLabs Artificial Intelligence Project 1

A simple deterministic chatbot that uses input sanitization,
a dictionary-based knowledge base, if-else logic, fallback handling,
and a continuous loop with clean exit commands.
"""

from typing import Dict, Iterable
import argparse


# Knowledge base: dictionary with 5+ user intents.
RESPONSES: Dict[str, str] = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey! What would you like to talk about?",
    "how are you": "I am running well. Thanks for asking!",
    "what is your name": "I am RuleBot, a simple rule-based AI chatbot.",
    "what can you do": "I can answer predefined questions using rule-based logic.",
    "help": "You can try: hello, how are you, what is your name, what can you do, ai, python, or bye.",
    "ai": "Artificial Intelligence is the ability of machines to simulate intelligent behavior.",
    "python": "Python is a popular programming language for AI and automation.",
    "thanks": "You are welcome!",
    "thank you": "You are welcome!",
}

EXIT_COMMANDS = {"bye", "exit", "quit", "goodbye"}
DEFAULT_RESPONSE = "Sorry, I do not understand that yet. Try typing 'help'."


def sanitize_input(user_input: str) -> str:
    """Normalize user input by removing extra spaces and converting to lowercase."""
    return " ".join(user_input.lower().strip().split())


def get_response(user_input: str) -> str:
    """Return a chatbot response using rule-based logic."""
    clean_input = sanitize_input(user_input)

    # Exit strategy: clean break command.
    if clean_input in EXIT_COMMANDS:
        return "Goodbye! Thanks for chatting."

    # Dictionary lookup with fallback response.
    return RESPONSES.get(clean_input, DEFAULT_RESPONSE)


def is_exit_command(user_input: str) -> bool:
    """Check whether the user wants to stop the chatbot."""
    return sanitize_input(user_input) in EXIT_COMMANDS


def run_chatbot() -> None:
    """Run the chatbot in a continuous loop until the user exits."""
    print("RuleBot: Hello! I am a rule-based chatbot. Type 'help' for options or 'bye' to exit.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"RuleBot: {response}")

        if is_exit_command(user_input):
            break


def run_demo(inputs: Iterable[str]) -> None:
    """Run a non-interactive demo for testing and documentation."""
    print("RuleBot: Hello! I am a rule-based chatbot. Type 'help' for options or 'bye' to exit.")
    for text in inputs:
        print(f"You: {text}")
        response = get_response(text)
        print(f"RuleBot: {response}")
        if is_exit_command(text):
            break


def main() -> None:
    parser = argparse.ArgumentParser(description="Rule-Based AI Chatbot")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a sample conversation instead of interactive mode.",
    )
    args = parser.parse_args()

    if args.demo:
        demo_inputs = ["HELLO", "what is your name", "AI", "unknown question", "bye"]
        run_demo(demo_inputs)
    else:
        run_chatbot()


if __name__ == "__main__":
    main()
