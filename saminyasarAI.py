print("Welcome to Samin Yasar's era 🚀")
import wikipedia
import datetime
import random

wikipedia.set_lang("en")

print("\n🤖 AI SMART CHATBOT STARTED")
print("Type 'bye' to exit\n")

# Smart AI replies
ai_replies = [
    "Let me think about it...",
    "Interesting question 🤔",
    "Searching knowledge base...",
    "I am checking Wikipedia...",
]

def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")

def get_date():
    return datetime.datetime.now().strftime("%d-%m-%Y")

while True:
    user = input("You: ").strip().lower()

    if user == "":
        print("Bot: Say something please 🙂\n")
        continue

    # Exit
    if user == "bye":
        print("Bot: Goodbye 👋")
        break

    # Greeting AI
    elif user in ["hello", "hi", "hey"]:
        print("Bot: Hello! I am your AI Wiki Assistant 🤖\n")

    # Name
    elif "your name" in user:
        print("Bot: I am Smart AI Wikipedia Bot 🤖\n")

    # Time
    elif user == "time":
        print("Bot:", get_time(), "\n")

    # Date
    elif user == "date":
        print("Bot:", get_date(), "\n")

    # Help
    elif user == "help":
        print("Bot: Ask me anything like:")
        print("- Einstein")
        print("- Bangladesh")
        print("- Quantum physics\n")

    else:
        try:
            print("Bot:", random.choice(ai_replies))

            # Wikipedia AI search
            result = wikipedia.summary(user, sentences=3)

            print("\n🧠 Answer:")
            print(result)
            print("\n----------------------\n")

        except wikipedia.exceptions.DisambiguationError as e:
            print("\nBot: I found multiple meanings 🤔")
            print("Try one of these:\n")

            for i in e.options[:6]:
                print("-", i)

            print()

        except wikipedia.exceptions.PageError:
            print("\nBot: I don't know this topic 😢")
            print("Try something like: 'physics', 'Elon Musk', 'AI'\n")

        except Exception as e:
            print("Bot Error:", e)