class Twitter:
    def __init__(self):
        self.count = 0
        self.user_feeds = defaultdict(list) # user_id : list 
        self.follow_map = defaultdict(set) # user_id : set of followee_id

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_feeds[userId].append([self.count, tweetId])
        if len(self.user_feeds[userId]) > 10:
            self.user_feeds[userId].pop(0)
        self.count -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        self.follow_map[userId].add(userId)
        if len(self.follow_map[userId]) >= 10:
            maxHeap = []
            for followeeId in self.follow_map[userId]:
                if followeeId in self.user_feeds:
                    index = len(self.user_feeds[followeeId]) - 1
                    count, tweetId = self.user_feeds[followeeId][index]
                    heapq.heappush(maxHeap, [-count, tweetId, followeeId, index - 1])
                    if len(maxHeap) > 10:
                        heapq.heappop(maxHeap)
            while maxHeap:
                count, tweetId, followeeId, index = heapq.heappop(maxHeap)
                heapq.heappush(minHeap, [-count, tweetId, followeeId, index])
        else:
            for followeeId in self.follow_map[userId]:
                if followeeId in self.user_feeds:
                    index = len(self.user_feeds[followeeId]) - 1
                    count, tweetId = self.user_feeds[followeeId][index]
                    heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])
        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.user_feeds[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follow_map[followerId]:
            self.follow_map[followerId].remove(followeeId)
