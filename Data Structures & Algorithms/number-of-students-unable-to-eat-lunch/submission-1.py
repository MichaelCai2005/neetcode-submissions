from collections import deque
from typing import List

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # circular 0, square 1. sandwiches in a stack
        # student in queue if prefer will take from stack. otherwise they will leave
        # input = students, sandwiches
        # output = # of students that can't eat
        queue = deque(students)
        count = 0
        length = len(queue)
        while count < len(queue) and len(queue) > 0:
            if queue[0] == sandwiches[0]:
                queue.popleft()
                sandwiches = sandwiches[1:]
                count = 0 
            else:
                queue.append(queue.popleft())
                count += 1
        return len(queue)

