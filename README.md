# Secret-Code-Generator

🎯 Objective:Convert normal text into a secret coded message (and back) using letter shifting — just like the Caesar Cipher.

✅ Python Code — Secret Code Generator
# Secret Code Generator
# By: Shaik Ruheena Kausar

# Function to encode message
def encode_message(message, shift):
    encoded = ""
    for char in message:
        if char.isalpha():  # only letters
            base = ord('A') if char.isupper() else ord('a')
            encoded += chr((ord(char) - base + shift) % 26 + base)
        else:
            encoded += char  # keep spaces/punctuation same
    return encoded

# Function to decode message
def decode_message(message, shift):
    decoded = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decoded += chr((ord(char) - base - shift) % 26 + base)
        else:
            decoded += char
    return decoded

# Main menu function
def secret_code_menu():
    while True:
        print("\n--- Secret Code Generator ---")
        print("1. Encode a Message")
        print("2. Decode a Message")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            text = input("Enter your message: ")
            shift = int(input("Enter shift number: "))
            print("Encoded Message:", encode_message(text, shift))

        elif choice == '2':
            text = input("Enter coded message: ")
            shift = int(input("Enter shift number: "))
            print("Decoded Message:", decode_message(text, shift))

        elif choice == '3':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# Run the program
secret_code_menu()

📷 Example Output:
--- Secret Code Generator ---
1. Encode a Message
2. Decode a Message
3. Exit
Enter your choice (1/2/3): 1
Enter your message: Hello World
Enter shift number: 3
Encoded Message: Khoor Zruog

Enter your choice (1/2/3): 2
Enter coded message: Khoor Zruog
Enter shift number: 3
Decoded Message: Hello World

💡 Concepts Used

String manipulation (isalpha(), ord(), chr())

Loops (for)

Functions (encode, decode, menu)

Modular arithmetic (% 26)

Input handling & menu system

🐶 Option 2: Virtual Pet Simulator
🎯 Objective:

Create a fun command-line pet that you can feed, play with, and keep happy.

✅ Python Code — Virtual Pet Simulator
# Virtual Pet Simulator
# By: Shaik Ruheena Kausar

import time

def show_status(pet):
    print(f"\n{pet['name']}'s Status:")
    print(f"Hunger: {pet['hunger']}")
    print(f"Happiness: {pet['happiness']}\n")

def feed_pet(pet):
    pet['hunger'] = max(0, pet['hunger'] - 20)
    pet['happiness'] = max(0, pet['happiness'] - 5)
    print(f"You fed {pet['name']}!")

def play_with_pet(pet):
    pet['happiness'] = min(100, pet['happiness'] + 20)
    pet['hunger'] = min(100, pet['hunger'] + 10)
    print(f"You played with {pet['name']}!")

def check_game_over(pet):
    if pet['hunger'] >= 100:
        print(f"\n{pet['name']} got too hungry and ran away! 💔")
        return True
    elif pet['happiness'] <= 0:
        print(f"\n{pet['name']} is too sad to continue... 😢")
        return True
    return False

def virtual_pet_game():
    pet_name = input("Enter your pet's name: ")
    pet = {"name": pet_name, "hunger": 50, "happiness": 50}

    print(f"\nWelcome to the Virtual Pet Simulator, {pet_name} is excited to see you! 🐾")

    while True:
        print("\n--- What would you like to do? ---")
        print("1. Feed Pet")
        print("2. Play with Pet")
        print("3. Check Status")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            feed_pet(pet)
        elif choice == '2':
            play_with_pet(pet)
        elif choice == '3':
            show_status(pet)
        elif choice == '4':
            print("Goodbye! See you next time! 🐕")
            break
        else:
            print("Invalid choice. Try again.")

        # Automatic hunger/happiness changes
        pet['hunger'] = min(100, pet['hunger'] + 5)
        pet['happiness'] = max(0, pet['happiness'] - 5)

        if check_game_over(pet):
            break

        time.sleep(1)

# Run the game
virtual_pet_game()

📷 Example Output:
Enter your pet's name: Coco

Welcome to the Virtual Pet Simulator, Coco is excited to see you! 🐾

--- What would you like to do? ---
1. Feed Pet
2. Play with Pet
3. Check Status
4. Quit
Enter your choice (1-4): 2
You played with Coco!

💡 Concepts Used

Dictionaries (store hunger & happiness)

Functions (feed, play, status)

Loops & conditions

Automatic value changes (simulation effect)

Game-over logic
