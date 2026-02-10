from black_jack_functions import *  
from db import get_db              
from main_functions import game_play, high_score, rules_credit  

import time
import sys


def main():

    get_db()  

    print(f"{'$':=<28}{'$'}")
    print(f"{'$'}{'BLACKJACK':^27}{'$'}")
    print(f"{'$':=<28}{'$'}")

    start_bal = 10000.0
    min_bal = 50.0

    while True:
        print(f"{'$':=<28}{'$'}")
        print("Main Menu:")
        print("  1. Solo Play")
        print("  2. Multi-player")
        print("  3. High Score")
        print("  4. Rules & Credits")
        print("  5. Quit")
        print(f"{'$':=<28}{'$'}")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            print("\nStarting Solo Play...")
            time.sleep(0.8)
            quit_game = game_play(start_bal, min_bal, solo=True)
            if quit_game:
                break

        elif choice == "2":
            print("\nStarting Multi-player mode...")
            time.sleep(0.8)
            quit_game = game_play(start_bal, min_bal, solo=False)
            if quit_game:
                break

        elif choice == "3":
            print("\n" + "="*30)
            high_score(start_bal)
            time.sleep(1.5)

        elif choice == "4":
            print("\n" + "="*30)
            rules_credit()
            time.sleep(2)

        elif choice == "5":
            print("\nThanks for playing!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
            time.sleep(1)


    print(f"{'$':=<28}{'$'}")
    print(f"{'$'}{'© 2024 Philip':^27}{'$'}")
    print(f"{'$':=<28}{'$'}")
    print("Goodbye! Come back soon ♠♥♣♦")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("The game will now exit.")
        sys.exit(1)