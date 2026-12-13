#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 05/15/2026  01/08/2026
# FILE:2252_Mallotey_grpLab.py
# NAME:Trivia
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Translate words into pirate language

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


import random

pirate_words = {
    "hello": "ahoy",
    "hi": "yo-ho-ho",
    "my": "me",
    "friend": "bucko",
    "sir": "matey",
    "where": "whar",
    "is": "be",
    "the": "th'",
    "there": "thar",
    "you": "ye"
}


def translate_word(word):
    punctuation = ""

    if word.endswith(",") or word.endswith("."):
        punctuation = word[-1]
        word = word[:-1]

    was_capitalized = word[0].isupper() if word else False
    lower_word = word.lower()

    if lower_word in pirate_words:
        translated = pirate_words[lower_word]

    elif lower_word.endswith("ing"):
        translated = lower_word[:-3] + "in'"

    else:
        translated = lower_word

    if was_capitalized:
        translated = translated.capitalize()

    return translated + punctuation


def translate_phrase(phrase):
    words = phrase.split()
    translated_words = []

    for word in words:
        translated_words.append(translate_word(word))

        if random.randint(1, 5) == 1:
            translated_words.append("arr")

    return " ".join(translated_words)


def main():
    print("English to Pirate Translator")
    print("----------------------------")

    keep_going = "y"

    while keep_going.lower() == "y":
        phrase = input("\nEnter a phrase to translate: ")

        while phrase.strip() == "":
            print("Error: You must enter something.")
            phrase = input("Enter a phrase to translate: ")

        pirate_translation = translate_phrase(phrase)

        print("\nPirate translation:")
        print(pirate_translation)

        keep_going = input("\nWould you like to translate another phrase? (y/n): ")

        while keep_going.lower() != "y" and keep_going.lower() != "n":
            print("Error: Please enter y or n.")
            keep_going = input("Would you like to translate another phrase? (y/n): ")

    print("\nFarewell, matey!")


main()
#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
