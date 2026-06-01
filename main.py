import random

print("🌟 Random Quote Generator 🌟")

try:
    with open("quotes.txt", "r", encoding="utf-8") as file:
        quotes = file.readlines()

    if not quotes:
        print("No quotes found 😢")
    else:
        while True:
            user = input("\nPress Enter for quote or type 'exit': ")

            if user.lower() == "exit":
                print("👋 Bye! Keep going 💪")
                break

            print("💡", random.choice(quotes).strip())

except FileNotFoundError:
    print("❌ quotes.txt file not found!")
