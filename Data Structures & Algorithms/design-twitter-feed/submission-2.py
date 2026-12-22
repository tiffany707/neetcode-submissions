from collections import defaultdict

class Twitter:

    def __init__(self):
        self.users = defaultdict(set) #key = userId values = who theyre following
        self.feed = []

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.users[userId].add(userId)
        self.feed.append([userId, tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        # print(self.feed, self.users)
        for i in range(len(self.feed) - 1, -1, -1):
            # print(self.feed[i][0])
            if self.feed[i][0] in self.users[userId]:
                res.append(self.feed[i][1])
            if len(res) == 10:
                break
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.users[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.users[followerId]:
            self.users[followerId].remove(followeeId)
