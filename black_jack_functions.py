import random
from chip import Chip
from card import Card
from difflib import SequenceMatcher


def gen_deck():
    deck_of_cards = []
    for card_type in ["♡", "◇", "♤", "♧"]:
        for card_value in [2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King", "Ace"]:
            card = Card(card_type, card_value)
            deck_of_cards.append(card)
    return deck_of_cards


def gen_chip():
    chip_pool = []
    for color in ["yellow", "purple", "black", "red", "green", "white"]:
        chip_pool.append(Chip(color))
    return chip_pool


def find_chip(cash):
    bag = []
    chips = gen_chip()
    curr_chip = chips[5]
    while cash > 0:
        for chip in chips:
            if cash >= len(chip) > len(curr_chip):
                curr_chip = chip
        cash -= len(curr_chip)
        bag.append(curr_chip)
        curr_chip = chips[5]
    return bag


def cal_win(bet, ratio, player):
    player.win_count()
    if player.chipset:
        bag = []
        wins = bet * ratio
        chips = gen_chip()
        curr_chip = chips[5]
        while wins > 0:
            for chip in chips:
                if bet >= len(chip) > len(curr_chip):
                    curr_chip = chip
            wins -= len(curr_chip)
            bag.append(curr_chip)
            curr_chip = chips[5]
        player.credit(bag)
    else:
        player.credit(bet * ratio)


def cal_lose(bet, player):
    player.debit(bet)
    player.lose_count()


def specific_chip_set(specific=True):

    chip_set = []

    size = {"yellow": 10}
    size2 = {"yellow": 8, "purple": 4}
    size3 = {"yellow": 5, "purple": 7, "black": 15, "green": 20}
    size4 = {"yellow": 6, "purple": 6, "black": 5, "green": 8, "red": 40, "white": 100}
    size5 = {"yellow": 4, "purple": 10, "black": 5, "green": 16, "red": 60, "white": 40}

    chip_set_type = [size, size2, size3, size4, size5]

    if specific is False:
        chip_type = random.choice(chip_set_type)
    else:
        chip_type = chip_set_type[3]

    chips = gen_chip()
    for chip in chips:
        try:
            for i in range(chip_type[chip.color]):
                chip_set.append(chip)
        except KeyError:
            pass

    return chip_set


def chip_value(color):
    chip = {"yellow": 1000, "purple": 500, "black": 100, "green": 25, "red": 5, "white": 1}
    return chip[color]


def color_match(color_guess):

    if color_guess == "y":
        return "yellow"
    elif color_guess == "p":
        return "purple"
    elif color_guess == "b":
        return "black"
    elif color_guess == "g":
        return "green"
    elif color_guess == "r":
        return "red"
    elif color_guess == "w":
        return "white"

    approx = ["", 0]

    for color in ["yellow", "purple", "black", "green", "red", "white"]:
        prev_match_ratio = approx[1]
        match_ratio = SequenceMatcher(None, color_guess, color).ratio()
        if 0.5 < match_ratio > prev_match_ratio:
            approx = color, match_ratio

    return approx[0]


def check_win(player, dealer):
    bet = player.curr_stake
    print(f"{'':-<29}")
    if len(player) == len(dealer) and len(player) < 22:
        print(f"Its a tie for Player {player.name}")
        player.tie_count()
    elif len(player) == 21:
        print(f"BLACK JACK, Player {player.name} Wins")
        cal_win(bet, 1.5, player)
    elif len(player) > 21:
        print(f"BUST, Player {player.name} Loses")
        cal_lose(bet, player)
    elif len(player) > len(dealer):
        print(f"Player {player.name} wins")
        cal_win(bet, 2, player)
    elif len(dealer) > 21:
        print(f"Player {player.name} wins, Dealer BUSTS")
        cal_win(bet, 1.5, player)
    elif len(dealer) > len(player):
        print(f"Player {player.name} loses")
        cal_lose(bet, player)


def small_commentary(player):
    # Comment according to balance
    if player.balance == 25000 and player.comment_index < 1:
        print(f"{'$':=<28}{'$'}")
        print(f"You seem to be on a roller coaster {player.name}, why don't you stake that 25k 🙄")
        player.comment_index = 1
    elif 25000 < player.balance < 50000 and player.comment_index < 2:
        print(f"{'$':=<28}{'$'}")
        print(f"{player.name} your a real luck magnet\nwhy don't you stake big 🙄 and keep the change")
        player.comment_index = 2
    elif 50000 <= player.balance < 100000 and player.comment_index < 3:
        print(f"{'$':=<28}{'$'}")
        print(f"{player.name} it's your lucky night I guess, pull out the big guns and go all out 😉")
        player.comment_index = 3
    elif 100000 <= player.balance < 150000 and player.comment_index < 4:
        print(f"{'$':=<28}{'$'}")
        print(f"Casino King {player.name}! really feeling it right"
              "We ain't forgetting that name in a hurry\nyou've almost put me out of business 😇\n"
              "Let go again! 🙃")
        player.comment_index = 4
    elif player.balance >= 150000 and player.comment_index < 5:
        print(f"{'$':=<28}{'$'}")
        print(f"😰 What! Nobody's made it this far, {player.name} I dare you to an all out draw 😕")
        player.comment_index = 5

    # comments according to streak
    if player.streak == 3:
        print(f"{'$':-<28}{'$'}")
        print(f"Woah {player.name} on a winning streak, feeling lucky? go all out 🙃")
    elif player.streak == -3:
        print(f"{'$':-<28}{'$'}")
        print(f"Oh no, {player.name} your on a losing streak. Not your luck day 🥺")
    elif player.tie_streak == 3:
        print(f"{'$':-<28}{'$'}")
        print(f"Very rare, {player.name} your on a tie streak 🙄")


def currency_display(value, crown, tail=""):
    value = round(float(value), 2)
    test = str(value).split(".")
    upper = test[0]
    try:
        lower = test[1]
        if int(lower) < 9 and len(lower) < 2:
            lower += "0"
    except IndexError:
        lower = "00"

    n = 0
    upper2 = ""
    for i in reversed(upper):
        n += 1
        upper2 += i
        if n % 3 == 0:
            upper2 += ","
    upper = ""
    n = 0
    for i in reversed(upper2):
        n += 1
        if n == 1 and i == ",":
            continue
        upper += i

    return crown + upper + "." + lower + tail
