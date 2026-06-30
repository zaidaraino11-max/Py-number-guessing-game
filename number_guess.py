import random


def menu():
    print("\n=== NUMBER GUESSING GAME ===")
    print("1. START")
    print("0. EXIT")


def difficulty():
    print("\nSELECT DIFFICULTY")
    print("1. EASY (1-9)")
    print("2. MEDIUM (10-99)")
    print("3. HARD (100-999)")


def generate_number(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(100, 999)


while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "0":
        print("Goodbye!")
        break

    if choice != "1":
        print("Invalid choice.\n")
        continue

    difficulty()

    try:
        level = int(input("Enter difficulty: "))
    except ValueError:
        print("Please enter a number.\n")
        continue

    if level not in (1, 2, 3):
        print("Invalid difficulty.\n")
        continue

    number = generate_number(level)

    while True:

        try:
            guess = int(input("Guess the number: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < number:
            print("⬆ TOO LOW!")

        elif guess > number:
            print("⬇ TOO HIGH!")

        else:
            print(f"\n🎉 Correct! The number was {number}")
            break

    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing!")
        break