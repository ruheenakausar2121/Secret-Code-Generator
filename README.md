Secret-Code-Generator

🎯 Objective:
Convert normal text into a secret coded message and decode it back using a letter-shifting cipher (similar to Caesar Cipher).

✅ Python Code — Secret Code Generator
By: Shaik Ruheena Kausar
# Secret Code Generator
# By: Shaik Ruheena Kausar

# -----------------------------------------------------------
# Function to encode message
# -----------------------------------------------------------
def encode_message(message, shift):
    encoded = ""
    for char in message:
        if char.isalpha():          # Check if character is a letter (A-Z or a-z)
            base = ord('A') if char.isupper() else ord('a')
            # Shift letter forward using modular math
            encoded += chr((ord(char) - base + shift) % 26 + base)
        else:
            encoded += char         # Keep spaces, numbers, and punctuation unchanged
    return encoded


# -----------------------------------------------------------
# Function to decode message
# -----------------------------------------------------------
def decode_message(message, shift):
    decoded = ""
    for char in message:
        if char.isalpha():          # Only letters are shifted
            base = ord('A') if char.isupper() else ord('a')
            # Reverse the shift to decode
            decoded += chr((ord(char) - base - shift) % 26 + base)
        else:
            decoded += char
    return decoded


# -----------------------------------------------------------
# Main menu function (lets user choose encode/decode)
# -----------------------------------------------------------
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


# -----------------------------------------------------------
# Run the Program
# -----------------------------------------------------------
secret_code_menu()

📷 Example Output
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

String manipulation — isalpha(), ord(), chr()

Functions (encode_message, decode_message, menu)

Loops (while, for)

Modular arithmetic (% 26)

User input handling

Menu-driven program structure

Clean + modular code design
