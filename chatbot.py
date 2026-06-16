# AI Quiz + Student Assistant Chatbot

print("=" * 50)
print("🤖 Welcome to AI Quiz + Student Assistant Chatbot")
print("=" * 50)

name = input("Enter your name: ")
print(f"\nHello {name}! Type 'help' to see available commands.")

score = 0

while True:

    user = input("\nYou: ").lower()

    # Greetings
    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you today?")

    # Help Menu
    elif user == "help":
        print("\nAvailable Commands:")
        print("1. syllabus")
        print("2. attendance")
        print("3. exam")
        print("4. internship")
        print("5. project")
        print("6. quiz")
        print("7. score")
        print("8. help")
        print("9. bye")

    # Student Assistant Section
    elif user == "syllabus":
        print("Bot: The syllabus includes Python, AI Basics, and Data Handling.")

    elif user == "attendance":
        print("Bot: Maintain at least 75% attendance.")

    elif user == "exam":
        print("Bot: Exams will be conducted at the end of the semester.")

    elif user == "internship":
        print("Bot: Internship duration is 4 weeks with project submission.")

    elif user == "project":
        print("Bot: Current project is AI Rule-Based Chatbot.")

    # Quiz Section
    elif user == "quiz":

        print("\nAI QUIZ STARTED!")
        print("------------------")

        q1 = input(
            "Q1. What does AI stand for?\n"
            "a) Artificial Intelligence\n"
            "b) Automatic Internet\n"
            "c) Advanced Input\n"
            "Answer: "
        ).lower()

        if q1 == "a":
            print("Correct!")
            score += 1
        else:
            print("Wrong! Correct answer: a")

        q2 = input(
            "\nQ2. Which language is most popular for AI?\n"
            "a) C\n"
            "b) Python\n"
            "c) HTML\n"
            "Answer: "
        ).lower()

        if q2 == "b":
            print("Correct!")
            score += 1
        else:
            print("Wrong! Correct answer: b")

        q3 = input(
            "\nQ3. AI is a branch of?\n"
            "a) Mechanical Engineering\n"
            "b) Civil Engineering\n"
            "c) Computer Science\n"
            "Answer: "
        ).lower()

        if q3 == "c":
            print("Correct!")
            score += 1
        else:
            print("Wrong! Correct answer: c")

        print("\nQuiz Completed!")

    elif user == "score":
        print(f"Bot: Your current quiz score is {score}")

    # Exit
    elif user in ["bye", "exit", "quit"]:
        print(f"Bot: Thank you {name}! Have a great day.")
        break

    # Unknown Command
    else:
        print("Bot: Sorry, I didn't understand that command. Type 'help'.")