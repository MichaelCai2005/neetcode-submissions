class MyStack:
    # use two queues. one to load data, the other in the opposite format that is the stack
    def __init__(self):
        self.s = deque()
        self.q = deque()

    def push(self, x: int) -> None:
        # 
        self.s.append(x)
        while self.q:
            self.s.append(self.q.popleft())
        
        temp = self.s
        self.s = self.q
        self.q = temp

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.q

# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()