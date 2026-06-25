# Project Report: Rule-Based AI Chatbot

## 1. Project Title

Task 1 - Rule-Based AI Chatbot

## 2. Project Goal

The goal of this project is to create a simple rule-based chatbot that responds to predefined user inputs. The chatbot demonstrates basic Artificial Intelligence concepts through control flow, decision-making logic, response mapping, and a continuous input loop.

## 3. Problem Statement

A chatbot should accept user input, understand simple predefined commands, return suitable responses, and continue running until the user enters an exit command. Since this is a rule-based chatbot, it does not learn from data. Instead, it uses hard-coded rules and a dictionary-based knowledge base.

## 4. Key Requirements Covered

| Requirement | Implementation |
|---|---|
| Handle greetings | Supports `hello`, `hi`, and `hey` |
| Handle exit commands | Supports `bye`, `exit`, `quit`, and `goodbye` |
| Use if-else logic | Checks exit commands before normal response lookup |
| Continuous loop | Uses `while True` until an exit command is entered |
| Knowledge base | Uses a Python dictionary with multiple predefined intents |
| Fallback response | Returns a default message when the input is unknown |
| Sanitization | Converts input to lowercase and removes extra spaces |

## 5. Methodology

The chatbot follows an Input-Process-Output model.

### Input

The user enters a message through the command line.

### Process

The program sanitizes the input by converting it to lowercase and removing unnecessary spaces. It then checks whether the input is an exit command. If not, it searches for the input in the response dictionary.

### Output

The chatbot prints the matching response. If no response is found, it prints a fallback message.

## 6. Main Logic

The main logic is implemented using these functions:

- `sanitize_input()` - normalizes the user message
- `get_response()` - returns the correct chatbot response
- `is_exit_command()` - checks whether the user wants to quit
- `run_chatbot()` - runs the continuous chatbot loop
- `run_demo()` - runs a sample non-interactive demo

## 7. Algorithm

1. Start the chatbot.
2. Display a welcome message.
3. Ask the user for input.
4. Convert the input to lowercase and remove extra spaces.
5. Check whether the input is an exit command.
6. If it is an exit command, display goodbye message and stop.
7. Otherwise, search the input in the response dictionary.
8. If a match is found, display the mapped response.
9. If no match is found, display the fallback response.
10. Repeat until the user exits.

## 8. Sample Output

```text
RuleBot: Hello! I am a rule-based chatbot. Type 'help' for options or 'bye' to exit.
You: HELLO
RuleBot: Hi there! How can I help you today?
You: what is your name
RuleBot: I am RuleBot, a simple rule-based AI chatbot.
You: AI
RuleBot: Artificial Intelligence is the ability of machines to simulate intelligent behavior.
You: unknown question
RuleBot: Sorry, I do not understand that yet. Try typing 'help'.
You: bye
RuleBot: Goodbye! Thanks for chatting.
```

## 9. Conclusion

This project successfully implements a basic rule-based AI chatbot. It demonstrates foundational AI concepts such as deterministic decision-making, input sanitization, response mapping, fallback handling, and continuous interaction. The chatbot can be extended by adding more intents, nested conditions, menu-based choices, or a simple graphical interface.
