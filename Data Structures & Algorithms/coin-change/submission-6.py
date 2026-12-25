class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        lookup = [amount + 1] * (amount + 1)

        lookup[0] = 0

        for i in range(1, amount + 1):
            for c in coins:
                target = i - c
                if target >= 0:
                    lookup[i] = min(lookup[i], lookup[target] + 1)
        print(lookup)
        return lookup[-1] if lookup[-1] != amount+1 else -1 

        