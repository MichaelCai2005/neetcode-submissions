class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # let's try to use quicksort

        # given a list with 2 values x and y what to do. Compare the squared values instead
        
        sq = []
        for x, y in points:
            point = x,y
            val = x**2 + y**2
            sq.append((val, point))
        
        # partition and sort the left and right of the list
        # use quick select to find the kth position of the element
        def partition(l, r,):
            pivot = sq[r][0]
            j = l

            # two pointers, one starts at 
            for i in range(l, r):
                if sq[i][0] < pivot:
                    sq[i], sq[j] = sq[j], sq[i]
                    j += 1

            sq[j], sq[r] = sq[r], sq[j]
            return j

        target = k - 1
        l, r = 0, len(sq) - 1
        # partition function helps in dividing based on the pivot. now just check if j is to the right or left or on it. If it's on it then done. if it's to the right (larger) then move r more 1 and then 
        while l <= r:
            pivot = partition(l , r)

            if pivot == target:
                break
            elif pivot < target:
                l = pivot + 1
            else:
                r = pivot - 1
        return [point for val, point in sq[:k]]
        
        
