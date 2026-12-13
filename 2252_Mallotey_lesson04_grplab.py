#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 03/15/2026  01/08/2026
# FILE:2252_Mallotey_Lesson03_indLab.py
# NAME:Rolling dice
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: rolls dice and adds number to show total

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


#Global varibales

from random import randint

def play():
    userin = input("Welcome to dice!! Would you like to play?{Y/N}:")
    return(userin)

def diceroll():
    d1 = randint(1,6)
    d2 = randint(1,6)

    return d1,d2
play1 = play()
if play1 == "Y" or play1 == "y":
    print("ok here we go!!")
    r1,r2 = diceroll()
    print(f"your first roll was {r1} and second roll was {r2} which gives {r1 + r2}")
    reroll = (input("would you like to roll again? {Y/N}"))
    if reroll == "Y" or reroll == "y":
        print("ok here we go!!")
        r1,r2 = diceroll()
        print(f"your first roll was {r1} and second roll was {r2} which gives {r1 + r2}")
    else:
        print("maybe next time :(")


from random import randint
def play():
    userin = input("Welcome to your test!! Are you ready?{Y/N}:")
    return(userin)
def diceroll():
    d1 = randint(1,10)
    d2 = randint(1,10)

    return d1,d2
play1 = diceroll()
if play1 == "Y" or play1 == "y":
    print("ok good luck")
    r1,r2 = diceroll()
    print(float(input(f"your first number is {r1} your second number is {r2} what is the sum? :\t")))
    total = r1 + r2
    if input == total:
        print("Yay you did it")
    else:
        print("Maybe take a walk and reflect and then try again.")
#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
