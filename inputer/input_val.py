from validations.checking import *

def input_indexes():
    while True:
        val = input("Replace up to 3 cards (Enter to keep all) > ").split()
        val = list(set(val))
        if len(val) > 3 or len(val) < 1:
            print("Invalid number of indices. try again")
            continue
        if not check_int(val):
            print("Indices must be numbers[1-5]. try again")
            continue
        else:
            return val