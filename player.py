from black_jack_functions import gen_chip, chip_value, currency_display, color_match


class Player:

    chipset = None
    min_bal = 50
    curr_stake = 0
    net_bal = 0
    hand = []
    box = []
    chip_bag = []
    streak = 0
    tie_streak = 0
    comment_index = 0

    def __init__(self, balance=0, name="Dealer"):
        self.net_bal = balance
        self.name = name

    @property
    def balance(self):
        if self.chipset:
            cost = 0
            for chip in self.chip_bag:
                try:
                    cost += chip_value(chip.color)
                except AttributeError:
                    pass
            return cost
        else:
            return self.net_bal

    @balance.setter
    def balance(self, value):
        self.net_bal = value

    def chip_num(self, bag, val=False):
        if val:
            chipBag = bag
        else:
            chipBag = self.chip_bag
        num = {}
        chips = gen_chip()
        count = 0
        for c_type in chips:
            try:
                for chip in chipBag:
                    if c_type.color == chip.color:
                        count += 1
                num[c_type.color] = count
                count = 0
            except AttributeError:
                pass
        return num

    def bet(self, stake):
        if self.chipset is False:
            try:
                stake = float(stake)
            except ValueError:
                print("Invalid bet")
                return False

            if stake > self.balance or stake < self.min_bal:
                if stake < self.min_bal:
                    print(f"Can't stake less than ${self.min_bal}")
                else:
                    print("Insufficient funds")
                return False
            else:
                self.curr_stake = stake
                return True

        elif self.chipset is True:

            cost = 0
            self.box = []
            try:
                stake = float(stake)
                print("invalid bet")
                return False
            except ValueError:
                pass

            stake = str(stake).strip().lower()
            process = stake.split(",")

            for item in process:
                self.box.append(item.split())

            temp = []
            for b in self.box:
                try:
                    num = int(b[0])
                    color = color_match(b[1])
                    if color in ["yellow", "purple", "black", "green", "red", "white"]:
                        cost += num * chip_value(color)
                        temp.append([num, color])
                    else:
                        raise IndexError
                except IndexError:
                    print("Invalid bet")
                    return False
            self.box = temp

            if cost < self.min_bal:
                print(f"Can't stake less than ${self.min_bal} worth of chips")
                return False

            num_chip = self.chip_num(None)
            for num, color in self.box:
                try:
                    if num_chip[color] < num:
                        raise KeyError
                except KeyError:
                    print("Insufficient Chips")
                    return False

            self.curr_stake = cost
            return True

    def credit(self, wins):
        if self.chipset:

            addition = self.chip_num(wins, val=True)
            self.chip_bag.extend(wins)

            print("Winnings: ", end="")
            for chip in addition:
                if addition[chip] > 0:
                    print(f"{addition[chip]} {chip}", end=" ")
            print("chips")

        else:
            self.balance += wins
            print(f"Winnings: {currency_display(wins, '$')}")

    def debit(self, amount):
        if self.chipset:
            updated = []
            for i in range(len(self.chip_bag)):
                check = True
                chip = self.chip_bag[i]
                for j in range(len(self.box)):
                    if self.box[j][1] == chip.color and self.box[j][0] > 0:
                        self.box[j][0] -= 1
                        check = False
                if check is True:
                    updated.append(chip)
            self.chip_bag = updated
        else:
            self.balance -= amount

    def hit(self, card):
        self.hand.append(card)

    def clear_hand(self):
        self.hand = []

    def view_hand(self):
        for hand in self.hand:
            print(hand)
        print(f"Score: {self.__len__()}")

    def win_count(self):
        if self.streak < 0:
            self.streak = 1
        else:
            self.streak += 1

        if self.tie_streak != 0:
            self.tie_streak = 0

    def lose_count(self):
        if self.streak > 0:
            self.streak = -1
        else:
            self.streak -= 1

        if self.tie_streak != 0:
            self.tie_streak = 0

    def tie_count(self):
        if self.streak != 0:
            self.streak = 0
        self.tie_streak += 1

    def __len__(self):
        hand_sum = 0
        for hand in self.hand:
            try:
                hand_sum += len(hand)
            except TypeError:
                pass
        return hand_sum
