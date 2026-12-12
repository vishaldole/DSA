from collections import deque
class MyStack:

    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)

    def pop(self) -> int:
        size = len(self.q)
        while size > 1:
            x = self.q.popleft()
            self.q.append(x)
            size -= 1
        return self.q.popleft()

    def top(self) -> int:
        size = len(self.q)
        while size > 1:
            x = self.q.popleft()
            self.q.append(x)
            size -= 1
        ans = self.q.popleft()
        self.q.append(ans)
        return ans
        
    def empty(self) -> bool:
        return len(self.q) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()