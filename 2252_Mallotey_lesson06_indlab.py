#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 05/15/2026  01/08/2026
# FILE:2252_Mallotey_indLab.py
# NAME:Trivia
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Simulate a test of all fifty states in the U.S.

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


import random


states = {
    "Alabama": "AL",
    "Alaska": "AK",
    "Arizona": "AZ",
    "Arkansas": "AR",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Delaware": "DE",
    "Florida": "FL",
    "Georgia": "GA",
    "Hawaii": "HI",
    "Idaho": "ID",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maine": "ME",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Montana": "MT",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Hampshire": "NH",
    "New Jersey": "NJ",
    "New Mexico": "NM",
    "New York": "NY",
    "North Carolina": "NC",
    "North Dakota": "ND",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Rhode Island": "RI",
    "South Carolina": "SC",
    "South Dakota": "SD",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Vermont": "VT",
    "Virginia": "VA",
    "Washington": "WA",
    "West Virginia": "WV",
    "Wisconsin": "WI",
    "Wyoming": "WY"
}



def run_quiz():
    correct = 0
    incorrect = 0
    missed = []


    questions = list(states.items())
    random.shuffle(questions)


    for state, abbreviation in questions:

        print("\nWhat state has the abbreviation:", abbreviation)

        try:
            answer = input("Enter the state name: ").strip()


            if answer == "":
                raise ValueError("Blank input is not allowed.")


            if answer.lower() == state.lower():
                print("Correct!")
                correct += 1
            else:
                print("Incorrect! The correct answer was", state)
                incorrect += 1
                missed.append(abbreviation)

        except ValueError as error:
            print("Error:", error)
            print("Question counted as incorrect.")
            incorrect += 1
            missed.append(abbreviation)


    print("\n--- Quiz Results ---")
    print("Correct Answers:", correct)
    print("Incorrect Answers:", incorrect)

    if missed:
        print("Abbreviations missed:")
        for item in missed:
            print(item)
    else:
        print("Perfect score! You missed none.")



def main():

    print("Welcome to the U.S. State Abbreviation Quiz!")

    play_again = "yes"

    while play_again.lower() == "yes":
        run_quiz()

        play_again = input("\nWould you like to play again? (yes/no): ")

    print("Thanks for playing!")



main()
#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
