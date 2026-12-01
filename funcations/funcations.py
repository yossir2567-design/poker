import random
from inputer.input_val import *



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
    return list_of_player
