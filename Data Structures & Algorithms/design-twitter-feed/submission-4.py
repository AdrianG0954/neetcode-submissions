class Twitter:
    """
    users and tweets have ids

    needed DS(s):
    tweets -> hashmap? (userid -> list[tweetId])
    followers -> hashmap (follower -> followee)


    """

    def __init__(self):
        self.tweets = defaultdict(list)
        self.followers = defaultdict(set) # followee -> [followers]
        self.time = 0 

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1
                
    def getNewsFeed(self, userId: int) -> List[int]:
        """
        10 most recent to least (desc)
        from whomever the user follows and the user themselves

        we can achieve this with a heap? 
        we can push tweets from followers and the user themselves
        and if we reach a size of 10, only evict the least recent (lowest)

        """
        poi = [userId]
        for follower in self.followers.get(userId, []):
            poi.append(follower)

        heap = []
        for p in poi:
            for time, tweet in self.tweets.get(p, []):
                if len(heap) < 10:
                    heapq.heappush(heap, (time,tweet))
                elif time > heap[0][0]:
                    heapq.heapreplace(heap, (time, tweet))

        self.time += 1
        out = []
        return [x[1] for x in sorted(heap, reverse=True)]
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)
        self.time += 1

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.followers[followerId]:
            return
        self.followers[followerId].remove(followeeId)
        self.time += 1
        
