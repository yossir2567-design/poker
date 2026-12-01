from db.cards import deck

from funcations.funcations import *
from printer.output import *

def play_pokker():
    cards = shuffling_cards(deck)

    list_of_player = dealing_cards(cards)
    list_of_diller = dealing_cards(cards)
    print_player_hand(list_of_player)
    while True:
        val = input("\nPress 1 to change your hand Or Enter to continue with the current hand: ")
        if val == "1":
            list_of_player = change_player_list(list_of_player, cards)
            print_player_hand(list_of_player)
            break
        elif not val.strip():
            print_player_hand(list_of_player)
            break
        else:
            print("Invalid choice try again.")
   

    




