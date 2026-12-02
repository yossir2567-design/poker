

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
    points_player = 0
    points_diller = 0
    
    for i in range(1,11):
        print()
        print(f"Hand {i} of 10 | Score: You {points_player} - Computer {points_diller}")
        
        from db.cards import deck
        c = deck.copy()
        cards = shuffling_cards(c)

        list_of_player = dealing_cards(cards)
        list_of_diller = sorted(dealing_cards(cards))
        list_of_player, replases = player_turn(list_of_player, cards)


        list_of_diller, replases_of_diller = diller_turn(list_of_diller, cards)
        print(f"Cards replaced: you {replases}, computer {replases_of_diller}.")

        print_hand(list_of_player, "Your final hand: ")
        print_hand(list_of_diller, "Computer hand: ")

        winner = comparisons(list_of_player, list_of_diller)
        if winner == "draw":
            print("It's a draw!")
        elif winner == "player":
            points_player += 1
            print("You win the hand!")
            

        elif winner == "computer":
            points_diller += 1
            print("Computer win the hand!")

        print(f"Score: You {points_player} - Computer {points_diller}\n\n\n")

    if points_player > points_diller:
        print("The winner is: You!")
    elif points_diller > points_player:
        print("The winner is: Computer!")
    else:
        print("The game ended in a draw.")
   

    




