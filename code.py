# Secret Code Generator
# By: Shaik Ruheena Kausar
# This program can encode and decode messages using a letter shift (Caesar Cipher).

# Function to encode a message
def encode_message(message, shift):
    """
    Shift each letter forward by 'shift' positions.
    Non-letter characters remain the same.
    """
    encoded = ""
    for char in message:
        if char.isalpha():  # check if the character is a letter
            base = ord('A') if char.isupper() else ord('a')
            encoded += chr((ord(char) - base + shift) % 26 + base)
        else:
            encoded += char
    return encoded

# Function to decode a message
def decode_message(message, shift):
    """
    Shift each letter backward by 'shift' positions.
    Non-letter characters remain the same.
    """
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
    """
    Displays a menu for the user to choose to encode, decode, or exit.
    Handles user input and calls appropriate functions.
    """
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

# Run the secret code menu
