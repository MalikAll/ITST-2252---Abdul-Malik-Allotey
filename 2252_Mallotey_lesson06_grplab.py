#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 05/15/2026  01/08/2026
# FILE:2252_Mallotey_grpLab.py
# NAME:Trivia
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: generates random numbers and puts them into a list and shows data based on numbers/list

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''

import random



def get_number():
    while True:
        try:
            amount = int(input("How many random numbers would you like to generate? "))

            if amount <= 0:
                print("Please enter a number greater than 0.")
            else:
                return amount

        except ValueError:
            print("Invalid input. Please enter a whole number.")



def generate_numbers(amount):
    numbers = []

    for i in range(amount):
        numbers.append(random.randint(0, 50))

    return numbers



def display_results(numbers):
    print("\nGenerated Numbers:")
    print(numbers)

    print("\nLowest Number:", min(numbers))
    print("Highest Number:", max(numbers))
    print("Total Sum:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))



def main():
    amount = get_number()

    numbers = generate_numbers(amount)

    display_results(numbers)



main()

# Leave console Open
print(input("Hit Enter to Close"))









    
