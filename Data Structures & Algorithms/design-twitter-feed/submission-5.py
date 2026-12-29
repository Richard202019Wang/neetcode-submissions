class Twitter:

    def __init__(self):
        self.followusers = defaultdict(set)
        self.tweets = defaultdict(list)
        self.timestamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.timestamp, tweetId))
        self.timestamp -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        total_posts = []
        total_posts += self.tweets[userId]
        for followee in self.followusers[userId]:
            total_posts += self.tweets[followee]
        result = []
        heapq.heapify(total_posts)
        while total_posts and len(result) < 10:
            most_recent = heapq.heappop(total_posts)
            result.append(most_recent[1])
        return result
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followusers[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followusers[followerId]:
            self.followusers[followerId].remove(followeeId)
        
