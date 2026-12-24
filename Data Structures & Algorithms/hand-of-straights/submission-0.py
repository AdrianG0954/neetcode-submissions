class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        hand.sort()
        count = Counter(hand)

        for n in hand:
            if count[n] <= 0:
                continue
            for i in range(n, n + groupSize):
                if i not in count or count[i] <= 0:
                    return False
                count[i] -= 1

        return True
