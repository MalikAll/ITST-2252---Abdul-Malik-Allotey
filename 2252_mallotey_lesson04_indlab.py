#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 03/05/2026  01/08/2026
# FILE:2252_Mallotey_Lesson03_indLab.py
# NAME:Rock paper scissors!!
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: play rock paper scissor with a computer

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


#Global varibales

import random

def play_game():
    name = input("Your name: ")
    user_score = 0
    computer_score = 0
    total_rounds = 0
    playing = "yes"

    while playing == "yes":
        winner_declared = False
        
        while winner_declared == False:
            options = ["rock", "paper", "scissors"] #another way to create a list to choose from instead of assigning number values to each option
            computer_choice = random.choice(options)
            
            user_choice = input("Enter rock, paper, or scissors: ")
            user_choice = user_choice.lower()
            
            print("Computer chose: " + computer_choice)

            if user_choice == computer_choice:
                print("It's a tie! Try again.")
            elif (user_choice == "rock" and computer_choice == "scissors") or \
                 (user_choice == "paper" and computer_choice == "rock") or \
                 (user_choice == "scissors" and computer_choice == "paper"):
                print("You got lucky this time, " + name)
                user_score = user_score + 1
                winner_declared = True
            else:
                print("HA HA you lose!")
                computer_score = computer_score + 1
                winner_declared = True

        total_rounds = total_rounds + 1
        print("Score -> " + name + ": " + str(user_score) + " | Computer: " + str(computer_score))
        
        playing = input("Play again? (yes/no): ")
        playing = playing.lower()

    print("Final Rounds Played: " + str(total_rounds))
    print("Final Score -> " + name + ": " + str(user_score) + " | Computer: " + str(computer_score))

play_game()

#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
