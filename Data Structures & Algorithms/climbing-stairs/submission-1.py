class Solution:
    def climbStairs(self, n: int) -> int:
        # we want to all the ways to go up the staircase

        # time complexity is too high, make a dictionary of previous values that we can use if it is already calcualted

        # dictionary with base case
        memo = {0 : 1, 1: 1}

        # make function
        def climb(steps):
            if steps not in memo:
                memo[steps] = climb(steps - 1) + climb(steps - 2)
            return memo[steps]
        return climb(n)
        