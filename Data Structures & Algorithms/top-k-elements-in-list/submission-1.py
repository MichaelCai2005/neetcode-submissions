class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # integer array nums, int k
        # find the most frequent elemnts and with k multiples. 
        # output is list with k multiples
        # edge case, if it donsn't exist then return empty list

        if len(nums) == 0 :
            return []
        dic = {}
        # we iterate through the list. 
        for i in nums:
            # if not found in dictionary, add to dictionary with value 1. 
            # if already found, +1 to the value. 
            if i in dic.keys():
                dic[i] += 1
            else:
                dic[i] = 1
        res = []
        count = 0 
        while count < k:
            res.append(max(dic, key=dic.get))
            dic.pop(max(dic, key=dic.get))
            count += 1
        return res
        

        # if not found in dictionary, add to dictionary with value 1. 
        # if already found, +1 to the value. 
        # after iterating through all of them. look for all the keys that have value of k. Add them all to a list
