class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maximum= max(piles)

        l = 1
        r = maximum

        while l < r:
            m = (r + l) // 2
            time = 0
            for p in piles:
                time += math.ceil(p / m)
            if time <= h:
                r = m
            else:
                l = m + 1
        #1 2 3 4
        #return r?
        return l

