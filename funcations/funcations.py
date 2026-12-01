import random

def shuffling_cards(cards):
    random.shuffle(cards)
    return cards


def dealing_cards(cards:list):
    list_of_player = []
    for i in range(5):
        list_of_player.append(cards.pop(0))
    return list_of_player
