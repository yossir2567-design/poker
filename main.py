from game.play import *



def main():
    while True:
        val = input("Press Enter to begin a game or E to Exit: ")
        if not val.strip():
            play_pokker()
        elif val.lower() == "e":
            break
        else: 
            print("Invalid chice try again.") 
if __name__ == "__main__":
    main()