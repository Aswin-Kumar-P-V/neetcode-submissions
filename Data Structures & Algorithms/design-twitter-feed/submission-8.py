class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.followersMap = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        idx = len(self.tweets[userId])
        node = [self.time, userId, tweetId, idx]
        self.tweets[userId].append(node)
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.followersMap[userId]
        users.add(userId)
        maxHeap = []
        for user in users:
            if self.tweets[user]:
                heapq.heappush(maxHeap, self.tweets[user][-1])
        res = []
        while maxHeap and len(res) < 10:
            _, userId, tweetId, idx = heapq.heappop(maxHeap)
            res.append(tweetId)
            if idx > 0:
                heapq.heappush(maxHeap, self.tweets[userId][idx - 1])    
        return res    

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followersMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if self.followersMap[followerId] and followeeId in self.followersMap[followerId]:
            self.followersMap[followerId].remove(followeeId)
        
