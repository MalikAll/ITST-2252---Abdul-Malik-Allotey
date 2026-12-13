#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 05/15/2026  01/08/2026
# FILE:2252_Mallotey_indLab.py
# NAME:Trivia
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Decode or encode a ceaser cipher

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''

def encode_message(message):
    encoded_words = []

    for word in message.split(" "):
        encoded_letters = []

        for char in word:
            if char.isalpha():
                number = ord(char.upper()) - ord("A") + 1
                encoded_letters.append(str(number))
            else:
                encoded_letters.append(char)

        encoded_words.append("-".join(encoded_letters))

    return " ".join(encoded_words)


def decode_message(message):
    decoded_words = []

    for word in message.split(" "):
        decoded_letters = word.split("-")

        decoded_word = ""

        for item in decoded_letters:
            try:
                if item.isdigit():
                    number = int(item)

                    if 1 <= number <= 26:
                        letter = chr(number + ord("A") - 1)
                        decoded_word += letter
                    else:
                        decoded_word += "?"
                else:
                    decoded_word += item

            except ValueError:
                decoded_word += "?"

        decoded_words.append(decoded_word)

    return " ".join(decoded_words)


def get_menu_choice():
    while True:
        print("\nDe/Coder Menu")
        print("1. Encode")
        print("2. Decode")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3"]:
            return choice
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def main():
    print("Welcome to the De/Coder Program!")

    while True:
        choice = get_menu_choice()

        if choice == "1":
            message = input("Enter a message to encode: ")
            encoded = encode_message(message)
            print("Encoded message:")
            print(encoded)

        elif choice == "2":
            message = input("Enter a message to decode: ")
            decoded = decode_message(message)
            print("Decoded message:")
            print(decoded)

        elif choice == "3":
            print("Goodbye!")
            break


main()
#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
