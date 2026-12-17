
import random
from datetime import datetime

responses = {
    "hello": [
        "Hi!",
        "Hello!",
        "Hey there!"
    ],

    "hi": [
        "Hello! How can I help you?",
        "Hi! Nice to meet you!"
    ],

    "hey": [
        "Hey! Nice to meet you!"
    ],

    "how are you": [
        "I'm fine, thanks!",
        "I'm doing great!",
        "I'm feeling awesome!"
    ],

    "thank you": [
        "You're welcome!",
        "Happy to help!",
        "No problem!"
    ],

    "who are you": [
        "I am PythonBot, your virtual assistant!"
    ],

    "what is your name": [
        "My name is PythonBot!"
    ],

    "good morning": [
        "Good morning! Have a wonderful day!"
    ],

    "good night": [
        "Good night! Sleep well!"
    ],

    "joke": [
        "Why did the computer go to the doctor? Because it had a virus!",
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why was the computer cold? Because it left its Windows open!"
    ],

    "how old are you": [
        "I am a computer program, so I don't have an age!"
    ],

    "what can you do": [
        "I can chat, tell jokes, show date and time, and calculate numbers!"
    ]
}


def welcome():

    print("\n" + "=" * 50)
    print("          WELCOME TO PYTHON CHATBOT")
    print("=" * 50)

    print("Chatbot: Hello! I am PythonBot.")
    print("Chatbot: I am here to chat with you.")
    print("Chatbot: Type 'help' to see available commands.")


def show_help():

    print("\n========== AVAILABLE COMMANDS ==========")

    print("hello              - Greeting")
    print("hi                 - Greeting")
    print("how are you        - Ask about chatbot")
    print("who are you        - Chatbot introduction")
    print("what is your name  - Ask chatbot name")
    print("what can you do    - Show chatbot features")
    print("joke               - Tell a random joke")
    print("time               - Show current time")
    print("date               - Show current date")
    print("calculate          - Open calculator")
    print("thank you          - Thank chatbot")
    print("help               - Show all commands")
    print("bye / exit / quit  - Close chatbot")

    print("=" * 50)


def calculator():

    print("\n===== PYTHON CALCULATOR =====")

    try:

        num1 = float(input("Enter first number: "))

        operator = input("Enter operator (+, -, *, /): ")

        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":

            if num2 == 0:
                print("Chatbot: Cannot divide by zero!")
                return

            result = num1 / num2

        else:
            print("Chatbot: Invalid operator!")
            return

        print("Chatbot: Result =", result)

    except ValueError:

        print("Chatbot: Please enter valid numbers!")


def show_date():

    current_date = datetime.now().strftime("%d-%m-%Y")

    print("Chatbot: Today's date is", current_date)


def show_time():

    current_time = datetime.now().strftime("%I:%M:%S %p")

    print("Chatbot: Current time is", current_time)


def chatbot():

    welcome()

    while True:

        user_input = input("\nYou: ").lower().strip()

        if user_input in ["bye", "exit", "quit"]:

            print("Chatbot: Goodbye! Have a nice day!")
            break

        elif user_input == "help":

            show_help()

        elif user_input == "date":

            show_date()

        elif user_input == "time":

            show_time()

        elif user_input == "calculate":

            calculator()

        elif user_input in responses:

            reply = random.choice(responses[user_input])

            print("Chatbot:", reply)

        else:

            print("Chatbot: Sorry, I don't understand that.")

            print("Chatbot: Type 'help' to see available commands.")


if __name__ == "__main__":

    chatbot()
