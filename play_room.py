import random
from black_jack_functions import gen_deck, check_win, currency_display
from db import get_db

db = get_db()
mycursor = db.cursor()

class Play_Room:

    turn = 0
    play_no = 0
    deck = []
    passive = []
    play_room = []

    def __init__(self, min_bal):
        self.min_bal = min_bal

    def push(self, player):
        self.play_room.append(player)
        self.play_no += 1

    def clear_play_room_hand(self):
        for player in self.play_room:
            player.clear_hand()

    def make_bet(self):
        count = 0
        remove_list = []
        self.passive.clear()
        for player in self.play_room:
            count += 1
            if count > 1:
                self.display_player_balance(player)
                while True:
                    if player.chipset:
                        bet = input("Make a bet: (").lower()
                    else:
                        bet = input("Make a bet: $").lower()
                    try:
                        if bet == "pass":
                            self.passive.append(player)
                            break
                        elif bet == "quit":
                            print(f"{'$':=<28}{'$'}")
                            print(f"{player.name} is leaving us")
                            remove_list.append(player)
                            break
                        elif bet == "reset":
                            p = ""
                            password = input("Enter password: ")

                            mycursor.execute(f"""SELECT password FROM BlackJack WHERE ID = '{1}'""")
                            for i in mycursor:
                                p = i[0]

                            if password == p:
                                mycursor.execute("UPDATE BlackJack SET score = %s, player = %s WHERE ID = %s",
                                                 ("10000", "Black Jack", 1))
                                db.commit()
                                print("** reset successful **")
                            else:
                                print("** reset unsuccessful **")
                        elif bet == "end":
                            self.play_room.clear()
                            return True
                        elif player.bet(bet):
                            break
                    except ValueError:
                        print("Invalid bet")
        for p1 in remove_list:
            self.play_room.remove(p1)

    @staticmethod
    def display_player_balance(player):
        print(f"{'$':=<28}{'$'}")
        print("Username:", player.name)
        if player.chipset is True:
            count = 0
            display_list = []
            num_chip_bag = player.chip_num(None)
            for chip in num_chip_bag:
                if num_chip_bag[chip] > 0:
                    display = f"{num_chip_bag[chip]} {chip}"
                    display_list.append(display)
            print("Chips: ", end="")
            size = len(display_list)
            for display in display_list:
                count += 1
                if count % 2 == 0:
                    print()
                print(display, end="")
                indx = display_list.index(display)
                if size > 1 and indx != size-1:
                    print(",", end=" ")
        else:
            print(f"BAL.: {currency_display(player.balance, '$')}", end="")
        print(f"\n{'$':=<28}{'$'}")

    def get_deck(self):
        self.deck = gen_deck()
        for i in range(2):
            random.shuffle(self.deck)

    def deal_out_cards(self):
        for i in range(2):
            for player in self.play_room:
                if player in self.passive:
                    continue
                player.hit(self.deck.pop())

    def dealer_cards(self, show=False):
        print(f"{'$':=<28}{'$'}")
        if show:
            print("Dealer's Card:")
            self.play_room[0].view_hand()
        else:
            print("Dealer's Card:")
            self.play_room[0].hide_hand()

    def dealer_choice(self):
        bust, blackjack, count = 0, 0, 0
        self.turn += 1
        dealer = self.play_room[0]
        num_players = self.play_no - len(self.passive)
        if len(dealer) < 17 and self.turn > 1:
            for player in self.play_room:
                count += 1
                if player in self.passive:
                    continue
                if count > 1:
                    if num_players == 1 and len(player) > 21:
                        return
                    elif num_players == 1 and len(player) == 21:
                        return
                    elif num_players > 1 and len(player) > 21:
                        bust += 1
                    elif num_players > 1 and len(player) == 21:
                        blackjack += 1
            if bust == num_players or blackjack == num_players:
                return
            else:
                dealer.hit(self.deck.pop())
                print("--------------------")
                print("Dealer: after hit")
                dealer.view_hand()

    def players_choice(self):
        count = 0
        for player in self.play_room:
            count += 1
            if player in self.passive:
                continue
            if count > 1:
                self.display_player_balance(player)
                player.view_hand()
                while len(self.play_room) != 0:
                    choice = input("Hit or Stay? (H/S): ").upper()
                    if choice in ['H', 'hit', 'Hit', 'HIT']:
                        player.hit(self.deck.pop())
                        print("--------------------")
                        print(f"Player({player.name}):")
                        player.view_hand()
                    elif choice in ['S', 'stay', 'Stay', 'STAY']:
                        break

    def win_lose_condition(self):

        count = 0
        dealer = self.play_room[0]
        remove_list = []

        for player in self.play_room:
            count += 1

            if player in self.passive:
                continue

            if count > 1:
                check_win(player, dealer)

                if player.balance < self.min_bal:
                    print(f"Player {player.name} is leaving so soon")
                    remove_list.append(player)

        for player in remove_list:
            self.play_room.remove(player)

        return len(self.play_room) == 1
