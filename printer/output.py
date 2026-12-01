def print_player_hand(packeg: list):
    print(f"Your hand: {", ".join(f"[{i}]: {item[1]}{item[2]}" for i, item in enumerate(packeg, 1))}")

