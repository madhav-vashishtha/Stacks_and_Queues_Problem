class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.length = 0
    
    def push(self,x):
        self.length += 1
        if self.top is None:
            self.top = Node(x)
            return
        else:
            newNode = Node(x)
            newNode.next = self.top
            self.top = newNode

    def pop(self):
        if self.top == None:
            return -1
        self.length -= 1
        x = self.top.data
        self.top = self.top.next
        return x
    
    def getTop(self):
        if self.top == None:
            return -1
        return self.top.data
    
    def size(self):
        return self.length
    
Stack = Stack()

Stack.push(5)
Stack.push(4)
Stack.push(3)
Stack.push(9)

print(Stack.size())
print(Stack.pop())
print(Stack.getTop())


