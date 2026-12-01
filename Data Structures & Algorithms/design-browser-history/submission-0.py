class LinkNode:
    def __init__(self, val: str):
        self.next = None
        self.prev = None
        self.val = val
class BrowserHistory:

    def __init__(self, homepage: str):
        # initialize homepage and step variable
        self.cur = LinkNode(homepage)

    def visit(self, url: str) -> None:
        # Visits url from the current page. It clears up all the forward history.
        new_page = LinkNode(url)
        new_page.prev = self.cur
        self.cur.next = new_page

        self.cur = new_page

        # clears all forward history


    def back(self, steps: int) -> str:
        # Move steps back in history. If you can only return x steps in the history and steps > x, you will return only x steps. Return the current url after moving back in history at most steps.
        for i in range(steps):
            if self.cur.prev is None:
                return self.cur.val
            else:
                self.cur = self.cur.prev
        return self.cur.val

    def forward(self, steps: int) -> str:
        for i in range(steps):
            if self.cur.next is None:
                return self.cur.val
            else:
                self.cur = self.cur.next
        return self.cur.val


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)