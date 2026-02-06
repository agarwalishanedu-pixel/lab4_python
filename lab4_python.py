"""
Program Name: Lab 4
My name: Ishan Agarwal
Purpose: Use idea of list, iteration, and the random class to generate a hand.
Starter Code: None
Date: 02/05/2026
"""
import random

cards = ["A", "2", "3",  "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
suits = ["c", "h", "s", "d"]

cards_num = int(input("How many cards do you want in your hand? "))

# The full deck with all the cards and suits combined, so cards don't repeat.
combined_deck = []
for suit in suits:
    for card in cards:
        combined_deck.append(card+suit)


if cards_num > len(combined_deck):
    print("Not enough cards available.")
else:
    # The hand of the user
    user_hand = []

    count = 0
    while count < cards_num:
        user_hand.append(combined_deck.pop(random.randint(0, len(combined_deck)-1)))
        count += 1

    print("Your hand: ")
    for card in user_hand:
       print(card)
    
    print(f"Total cards: {cards_num}")