import datetime
print(" Hello! I am Pavani's Chatbot ")
print(" Type 'help' to see options")
print(" Type 'bye' to exit")
while True:
    user = input("\nYou: ").lower()
    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")
    elif "your name" in user:
        print("Bot: I am a rule-based chatbot created for AI Internship.")
    elif "how are you" in user:
        print("Bot: I am doing great! Thanks for asking.")
    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)
    elif "date" in user:
        today = datetime.date.today()
        print("Bot: Today's date is", today)
    elif user == "help":
        print("Bot: You can ask me:")
        print("Say hello")
        print("Ask my name")
        print("Ask time or date")
        print("Type bye to exit")
    elif "internship" in user:
        print("Bot: Internships help us gain real-world experience!")
    elif user== "bye":
        print("Bot: Goodbye! Have a wonderful day")
        break
    else:
        print("Bot: Sorry, I didn't understand. Type 'help' to see options.")