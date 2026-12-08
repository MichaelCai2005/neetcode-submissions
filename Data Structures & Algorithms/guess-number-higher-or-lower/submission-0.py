# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        # guess(number) gives 0, -1 , or 1 wcorrespond to correct
        l = 1
        r = n
        while l <= r:
            m = l + (r - l)//2
            if guess(m) == -1:
                r = m - 1
            elif guess(m) == 1:
                l = m + 1
            else:
                break
        
        return m