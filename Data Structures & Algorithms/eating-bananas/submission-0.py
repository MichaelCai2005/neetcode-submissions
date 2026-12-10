class Solution:
    # code to determine how fast to eat, the list, and the eating rate and time
    def eatPile(self, piles: List[int], k: int):
        count = 0
        for i in piles:
            c = (i+k- 1)//k
            count += c
        return count

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles # of banans, how long to eat bananas in h hours. k eating rate per hour. cannot eat from anotherp ile in the same hour if pile has less than k banans
        l = 1
        r = max(piles)
        ans = r

        while l <= r:
            mid = l + (r-l)//2
            
            # if less than h, keep moving down
            if self.eatPile(piles, mid) <= h:
                r = mid - 1
                ans =  mid
            
            # if more than h, move up
            elif self.eatPile(piles, mid) > h:
                l = mid + 1
        
        return ans

    
