# STACKS
stack = []

stack.append(1)
stack.append(2)
stack.append(3)
print(stack)
stack.pop()
stack.pop()
print(stack)

stack.append(10)
stack.append(7)
stack.append(4)
stack.append(8)
print(stack)
top = stack[-1]
print(top)

stack[3] # Invalid stack operation

# QUEUE
from collections import deque

q = deque()

#enqueue / push
q.append(12)
q.append(2)
q.append(11)

print(q)

#dequeue / pop
q.popleft()

print(q)

q.append(10)
q.append(5)
q.append(9)

print(q)

# Peek (front element)
front = q[0]

# Peek (last element)
peek_top = q[-1]

print(f'front is {front}')
print(f'peek/top is {peek_top}')