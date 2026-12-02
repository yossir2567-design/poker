def silinc(hand):
    values = []
    types = []
    for item in hand:
        values.append(item[0])
        types.append(item[2])
    return values, types


def flash(hand):
    values, types = silinc(hand)
    return len(set(types)) == 1





def same_cards(counts:dict, num:int, secound=None):
    if secound:
        return num in counts.values() and secound in counts.values()
    else:
        return num in counts.values()


     
def two_caple(counts:dict):
    counter = 0
    for v in counts.values():
        if v == 2:
            counter += 1
    return counter == 2



def counts_val(hand):
    my_dict = {}
    for c in hand:
        my_dict[c[0]] = sum(map(lambda t: t.count(c[0]), hand))
    return my_dict







def pop_diller_list(hand, my_dict, nums:list):
    for k,v in my_dict.items():
        if v in nums:
            for l in hand[::-1]:
                if l[0] != k:
                    hand.remove(l)
    return hand




def update_hand(hand:list, cards:list):
    while len(hand) < 5:
        hand.append(cards.pop(0))
    return hand


def change_diller_list(list_of_diller:list, cards:list, num:int):
    for i in range(num):
        list_of_diller.pop(0)
        list_of_diller.append(cards.pop(0))
    return list_of_diller





def find_the_high(counts_hand):
    max_hand = 0
    for k,v in counts_hand.items():
        if v >= 2:
            continue
        if k > max_hand:
            max_hand = k
    return max_hand
        





