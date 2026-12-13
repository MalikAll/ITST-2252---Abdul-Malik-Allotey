#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 05/12/2026  01/08/2026
# FILE:2252_Mallotey_finalLab.py
# NAME:Trivia
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Simulate a trivia game similar to jeopardy

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


#Global varibales
import random

questions = [
    {
        "question": "What is the bodies largest organ?",
        "choices": ["heart", "veins", "kidney", "skin"],
        "answer": "4"
    },
    {
        "question": "What is the largest grossing movie of all time?",
        "choices": [
            "Avatar",
            "Avengers endgame",
            "Avatar The Last Airbender",
            "Avatar the way of the water"
        ],
        "answer": "1"
    },
    {
        "question": "In The Simpsons, what football team has Homer always wanted to own?",
        "choices": ["Washington Redskins", "Dallas Cowboys", "Denver Broncos", "Cleveland Browns"],
        "answer": "2"
    },
    {
        "question": "How many Fast & Furious movies are fully made and out?",
        "choices": ["9", "11", "12", "10 (including the part 1)"],
        "answer": "4"
    },
    {
        "question": "Who won superbowl LX?",
        "choices": ["Boston Red Sox", "Seattle Seahwks", "New england Patriots", "Cleveland Brown"],
        "answer": "2"
    }
]


def get_player_answer():
    """Pulls and checks the player's answer using try/except/else/finally."""
    while True:
        try:
            answer = int(input("Enter your answer 1-4: "))

            if answer < 1 or answer > 4:
                raise ValueError

        except ValueError:
            print("Invalid input. Please enter a number from 1 to 4.")

        else:
            return str(answer)

        finally:
            print()


def play_game(player_name):
    """Runs one full round of the trivia game."""
    correct = 0
    incorrect = 0

    game_questions = questions.copy()
    random.shuffle(game_questions)

    print(f"\nGood luck, {player_name}! Let's begin!\n")

    for number, item in enumerate(game_questions, start=1):
        print(f"Question {number}:")
        print(item["question"])

        for index, choice in enumerate(item["choices"], start=1):
            print(f"{index}. {choice}")

        player_answer = get_player_answer()

        if player_answer == item["answer"]:
            print("Correct!")
            correct += 1
        else:
            print("Incorrect.")
            print(f"The correct answer was: {item['choices'][int(item['answer']) - 1]}")
            incorrect += 1

        print(f"Current Score: {correct} correct, {incorrect} incorrect")
        print("-" * 50)

    print("\nFinal Results")
    print("=" * 50)
    print(f"Player: {player_name}")
    print(f"Final Correct Answers: {correct}")
    print(f"Final Incorrect Answers: {incorrect}")
    print(f"Final Score: {correct} out of {len(game_questions)}")
    print("=" * 50)


def main():
    """Main line logic for the trivia game."""
    print("Welcome to the Trivia Game!")
    player_name = input("Enter your name: ")

    play_again = "yes"

    while play_again.lower() == "yes" or play_again.lower() == "y":
        play_game(player_name)

        play_again = input("\nWould you like to play again? Enter yes or no: ")

    print(f"\nThanks for playing, {player_name}!")


main()
#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
