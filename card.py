class Card:

    dummy_digit = 0

    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def __str__(self):
        return f"{self.value} {self.suit}"

    def __len__(self):
        if self.dummy_digit > 0:
            return self.dummy_digit

        if self.value in ["Jack", "Queen", "King"]:
            return 10
        elif self.value == "Ace":
            choice = input("Choose value of card, either 1 or 11: ")
            if choice == "1":
                self.dummy_digit = 1
                return self.dummy_digit
            elif choice == "11":
                self.dummy_digit = 11
                return self.dummy_digit
            else:
                pass
        else:
            return int(self.value)

    def cmp_ace(self, value):
        self.dummy_digit = value
