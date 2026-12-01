from db.cards import deck

from funcations.funcations import *
from printer.output import *

def player_turn(list_of_player, cards):
    print_player_hand(list_of_player)
    while True:
        val = input("\nPress 1 to change your hand Or Enter to continue with the current hand: ")
        if val == "1":
            list_of_player, replases = change_player_list(list_of_player, cards)
            print_player_hand(list_of_player)
            break
        elif not val.strip():
            print_player_hand(list_of_player)
            replases = 0
            break
        else:
            print("Invalid choice try again.")
    return list_of_player, replases



def diller_turn(list_of_diller, cards):
    list_of_diller, replases_of_diller = diller_list(list_of_diller, cards)
    return list_of_diller, replases_of_diller



    



def play_pokker():
    cards = shuffling_cards(deck)

    list_of_player = dealing_cards(cards)
    list_of_diller = sorted(dealing_cards(cards))
    list_of_player, replases = player_turn(list_of_player, cards)


    list_of_diller, replases_of_diller = diller_turn(list_of_diller, cards)
    print(f"Cards replaced: you {replases}, computer {replases_of_diller}.")

    print_hand(list_of_player, "Your final hand: ")
    print_hand(list_of_diller, "Computer hand: ")


   

    




