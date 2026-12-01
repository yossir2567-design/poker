hand = [(5, '2', '♦'), (2, '3', '♦'), (2, '4', '♦'), (5, '5', '♦'), (5, '6', '♦')]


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
    
    
    

    
    
    

def same_cards(counts:dict, num:int, secound=None):
    if secound:
        return num in counts.values() and secound in counts.values()
    else:
        return num in counts.values()

print(same_cards(counts_val(hand), 3 , 2))