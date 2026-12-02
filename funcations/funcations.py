import random
from inputer.input_val import *
from validations.level_hand import *


def shuffling_cards(cards):
    random.shuffle(cards)
    return cards


def dealing_cards(cards:list):
    list_of_player = []
    for i in range(5):
        list_of_player.append(cards.pop(0))
    return list_of_player


def change_player_list(list_of_player:list, cards:list):
    indexes = input_indexes()
    for c in indexes:
        list_of_player.pop(int(c)-1)
        list_of_player.insert(int(c)-1, cards.pop(0))
    return list_of_player ,len(indexes)


def diller_list(list_of_diller:list, cards:list)->list:
    counts = counts_val(list_of_diller)
    level = creat_level(counts, list_of_diller)
    replas = 0
    if level == 7:
        list_of_diller = change_diller_list(list_of_diller, cards, 3)
        replas = 3
    elif level == 6:
        pop_diller_list(list_of_diller, counts, [2])
        list_of_diller = update_hand(list_of_diller, cards)
        replas = 3
    elif level == 5:
        pop_diller_list(list_of_diller, counts, [2])
        list_of_diller = update_hand(list_of_diller, cards)
        replas = 1
    elif level == 4:
        pop_diller_list(list_of_diller, counts, [3])
        list_of_diller = update_hand(list_of_diller, cards)
        replas = 2
    elif level in [1,2,3]:
        list_of_diller = list_of_diller
    return list_of_diller, replas



def comparisons(list_of_player, list_of_diller):
    counts_player = counts_val(list_of_player)
    counts_diller = counts_val(list_of_diller)

    if counts_diller == counts_player:
        return "draw"
    level_player = creat_level(counts_player, list_of_player)
    level_diller = creat_level(counts_diller, list_of_diller)

    if level_player < level_diller:
        winner = "player"
    elif level_diller < level_player:
        winner = "computer"

    if level_player == level_diller:

        while True:
            if counts_diller == counts_player:
                return "draw"

            high_player = find_the_high(counts_player)
            high_diller = find_the_high(counts_diller)

            if high_player > high_diller:

                winner = "player"
                break
            elif high_diller > high_player:

                winner = "computer"
                break
            elif high_player == high_diller:
                del counts_player[high_player]
                del counts_diller[high_diller]
                continue
    if winner:
        return winner
        
        



        





def creat_level(counts:dict, hand:list):
    if same_cards(counts, 4):
        return 1
    elif same_cards(counts, 2 ,3):
        return 2
    elif flash(hand):
        return 3
    elif same_cards(counts, 3):
        return 4
    elif two_caple(counts):
        return 5
    elif same_cards(counts, 2):
        return 6
    else:
        return 7
