class TimeMap:

    def __init__(self):
        self.timeline = collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeline[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        key = self.timeline[key]
        l = 0
        r = len(key) - 1

        if r == -1:
            return ""

        while l < r:
            #[1,2,3]
            m = math.ceil((l + r) /2)
            if timestamp == key[m][1]:
                return key[m][0]
            elif timestamp > key[m][1]:
                l = m
            else:
                r = m - 1
        return key[l][0] if key[l][1] <= timestamp else ""
        
        
