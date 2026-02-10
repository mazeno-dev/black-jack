from player import Player


class Dealer(Player):

    def hide_hand(self):
        n = 0
        for hand in self.hand:
            n += 1
            if n == 2:
                print("** ***")
                continue
            print(hand)

    def __len__(self):
        hand_sum = 0
        check = False
        ace_card = []
        for hand in self.hand:
            if hand.value == "Ace":
                ace_card.append(hand)
                check = True
                continue
            hand_sum += len(hand)
        if check:
            for ace in ace_card:
                if (hand_sum + 11) > 21:
                    ace.cmp_ace(1)
                else:
                    ace.cmp_ace(11)
                hand_sum += len(ace)
        return hand_sum
