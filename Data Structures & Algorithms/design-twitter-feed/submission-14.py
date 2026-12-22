from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.users = defaultdict(set) #key = userId values = who theyre following
        self.feed = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.users[userId].add(userId)
        self.feed[userId].append([tweetId, self.time])
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        h = []
        for u in self.users[userId]:
            if self.feed[u]:
                heapq.heappush(h, [-self.feed[u][-1][1], self.feed[u][-1][0], u, -2])
        #--------------
        while h:
            tweet = heapq.heappop(h)
            res.append(tweet[1])
            if len(self.feed[tweet[2]]) + tweet[3] >= 0:
                heapq.heappush(h, [-self.feed[tweet[2]][tweet[3]][1], self.feed[tweet[2]][tweet[3]][0], tweet[2], tweet[3] - 1])
            if len(res) == 10:
                break
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.users[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.users[followerId]:
            self.users[followerId].remove(followeeId)
