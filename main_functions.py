from black_jack_functions import * 
from play_room import Play_Room
from player import Player
from dealer import Dealer
from db import get_db
import time


def game_play(start_bal=1000.0, min_bal=5.0, solo=True):
    """
    Main game loop for Blackjack.
    Returns True if the user wants to quit the entire application.
    """
    db = get_db()
    cursor = db.cursor()

    game_on = True

    play_room = Play_Room(min_bal)
    dealer = Dealer()
    play_room.play_room.clear()

    if not solo:
        while True:
            try:
                print(f"{'$':=<28}{'$'}")
                play_no = int(input("How many Players? (2-4): "))
                if 2 <= play_no <= 4:
                    break
                print("Please enter a number between 2 and 4.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    else:
        play_no = 1

    print(f"{'$':=<28}{'$'}")
    chipset_toggle = input("Chips? (Yes/No): ").strip().lower()

    play_room.push(dealer)

    for _ in range(play_no):
        print(f"{'$':-<28}{'$'}")
        name = input("Enter username: ").strip()
        if not name:
            name = f"Player {_ + 1}"

        player = Player(start_bal, name)

        if chipset_toggle in ("yes", "y"):
            player.chipset = True
            player.chip_bag = specific_chip_set(specific=True)
        else:
            player.chipset = False

        play_room.push(player)

    while game_on:
        round_on = False

        # Check and update high score
        score = high_score(start_bal, value=True)

        for p in play_room.play_room:
            if not hasattr(p, 'balance'):
                continue
            if p.balance > float(score or 0) and p.balance > start_bal:
                cursor.execute(
                    "UPDATE BlackJack SET score = ?, player = ? WHERE ID = 1",
                    (p.balance, p.name)
                )
                db.commit()
                print(f"→ New high score! {p.name} with {currency_display(p.balance, '$')}")

        play_room.get_deck()
        play_room.clear_play_room_hand()

        for player in play_room.play_room:
            if player in getattr(play_room, 'passive', []):
                continue
            small_commentary(player)

        if play_room.make_bet():
            return True 

        if len(play_room.play_room) > 1:
            round_on = True
        else:
            game_on = False

        while round_on:
            play_room.deal_out_cards()
            play_room.dealer_cards()
            play_room.players_choice()
            play_room.dealer_cards(show=True)
            play_room.dealer_choice()

            if play_room.win_lose_condition():
                game_on = False

            round_on = False

    return False 


def high_score(start_bal, value=False):
    """
    Display or return the current high score.
    """
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT score, player FROM BlackJack WHERE ID = 1")
    row = cursor.fetchone()

    if row:
        score, player_name = row
    else:
        score = None
        player_name = "No one yet"

    if not value:
        print(f"{'$':=<28}{'$'}")
        if score is not None and float(score) > start_bal:
            print("Current High Score")
            print(f"BAL.: {currency_display(score, '$')}")
            print(f"Username: {player_name}")
        else:
            print("** No High Score Yet **")
        print(f"{'$':=<28}{'$'}")
    else:
        return score


def rules_credit():
    """
    Display game rules and credits.
    """
    time_dur = 0.6

    print(f"{'$':=<28}{'$'}")
    print("BLACKJACK RULES:")
    print("• Everyone plays against the dealer.")
    print("• Goal: Get closer to 21 than the dealer without going over (bust).")
    print("• Cards: 2–10 = face value | J, Q, K = 10 | A = 1 or 11")
    print("• Dealer shows one card face up, one face down.")
    print("• Blackjack (Ace + 10-value card) wins immediately (unless dealer matches).")

    time.sleep(time_dur)

    print("\nCHIP MODE:")
    print("Answer 'Yes' to 'Chips?' to use casino-style chips:")
    print("  Yellow  → $1,000")
    print("  Purple  → $500")
    print("  Black   → $100")
    print("  Green   → $25")
    print("  Red     → $10")
    print("  White   → $1")
    print("Choose 'No' to use plain cash betting.")

    time.sleep(time_dur)

    print("\nBETTING COMMANDS:")
    print("  pass   → skip this round")
    print("  quit   → exit the game")
    print("  end    → end current round (multiplayer only)")
    print("  reset  → reset high score (password required)")

    time.sleep(time_dur)

    print("\nCREDITS:")
    print("Philip")
    print("@Computer Science Dept., NDU")
    print("Contact: NIL")
    print(f"{'$':=<28}{'$'}")

def reset_high_score():
    db = get_db()
    cursor = db.cursor()
    print(f"{'$':=<28}{'$'}")
    password = input("Enter reset password: ").strip()
    if password == "blackjacklnj":
        cursor.execute(
            "UPDATE BlackJack SET score = ?, player = ? WHERE ID = 1",
            (1000.0, "No one yet")
        )
        db.commit()
        print("High score has been reset to $1,000!")
    else:
        print("Incorrect password.")
    print(f"{'$':=<28}{'$'}")