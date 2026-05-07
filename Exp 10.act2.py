# -*- coding: utf-8 -*-
"""
Created on Thu May  7 10:58:52 2026

@author: Agce
"""

# Number Guessing Game
import random

number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == number:
    print("Correct! You guessed the number.")
else:
    print("Wrong! The number was", number)
    