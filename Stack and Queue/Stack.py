#                              #Chai and code

# # push and pop in stack using insert()
# class stack:
#     def __init__(self):
#         self.s=[]
#     def length(self):
#         return len(self.s)
#     def push(self,value):
#         self.s.insert(0,value)
#     def peek(self):
#         if len(self.s) == 0:
#             raise Exception("Stack is Empty")
#         else:
#             return self.s[0]
#     def pop(self):
#         if len(self.s)==0:
#             raise Exception("Stack is empty")
#         else:
#             return self.s.pop(0)
# stk=stack()
# # stk.pop()#   raise Exception("Stack is empty")
# stk.push(10)
# stk.push(20)
# stk.push(30)
# print(stk.peek())
# print(stk.pop())
# print(stk.pop())
# print(stk.pop())


# # push and pop using appened()
# class stack:
#     def __init__(self):
#         self.s=[]
#     def length(self):
#         return len(self.s)
#     def push(self,value):
#         self.s.append(value)
#     def peek(self):
#         if len(self.s) == 0:
#             raise Exception("Stack is Empty")
#         else:
#             return self.s[0]
#     def pop(self):
#         if len(self.s)==0:
#             raise Exception("Stack is empty")
#         else:
#             return self.s.pop(0)
# stk=stack()
# # stk.pop()#   raise Exception("Stack is empty")
# stk.push(10)
# stk.push(20)
# stk.push(30)
# print(stk.peek())
# print(stk.pop())
# print(stk.pop())
# print(stk.pop())


# class Stack:
#     def __init__(self):
#         self.items=[]
#     def is_empty(self):
#         return len(self.items) == 0
#     def push(self,items):
#         self.items.append(items)
#     def pop(self):
#         if len(self.items) == 0:
#             return "Cannot pop,stack is empty"
#         x=self.items.pop()
#         return x
#     def top(self):
#         if len(self.items)==0:
#             return "Cannot top,stack is empty"
#         return self.items[-1]
#     def size(self):
#         return len(self.items)
# stack=Stack()
# stack.push(5)
# stack.push(10)
# stack.push(15)
# print(f"Stack content ={stack}")
# print(f"Popped item ={stack.pop()}")
# print(f"Stack content={stack}")
# print(f"Top item after pop={stack.top()}")
# print(f"Stack is empty = {stack.is_empty()}")










#                             #code and debug
# #Implementing stack using queue
# from collections import deque
# class StackUsingQueue:
#     def __init__(self):
#         self.queue = deque()

#     def push(self,item):
#         self.queue.append(item)
#         for _ in range(len(self.queue)-1):
#             self.queue.append(self.queue.popleft())
    
#     def pop(self):
#         if len(self.queue)==0:
#             return "Stack is empty"
#         return self.queue.popleft()

#     def top(self):
#         if len(self.queue)==0:
#             return "Stack is empty"
#         return self.queue[0]

#     def is_empty(self):
#         return len(self.queue)==0

#     def size(self):
#         return len(self.queue)
    
# stk=StackUsingQueue()
# stk.push(100)
# stk.push(200)
# stk.push(300)
# stk.push(400)

# print(stk.top())
# print(stk.pop())
# print(stk.pop())
# print(stk.top())
# stk.push(5)
# print(stk.top())
# print(stk.pop())



# #Implementing stack using DLL.
# class StackUsingDLL:
#     def __init__(self):
#         self.stack=[]
# class Node:
#     def __init__(self,value=None):
#         self.data=value
#         self.next=None
#         self.prev=None
# class DoublyLL:
#     def __init__(self):
#         self.head=None
    # def insertAtEnd(self,value):
    #     temp=Node(value)
    #     if(self.head==None):
    #         self.head=temp
    #         return
    #     t=self.head
    #     while (t.next != None):
    #         t=t.next
    #     t.next=temp
    #     temp.prev=t


#     def printDLL(self):
#         t1=self.head
#         while(t1.next != None):
#             print(t1.data,end=" <-->")
#             t1=t1.next
#         print(t1.data)

# # obj=DoublyLL()
# # obj.insertAtEnd(10)
# # obj.insertAtEnd(20)
# # obj.insertAtEnd(30)
# # obj.insertAtEnd(40)
# # # obj.insertAtBeg(5)
# # obj.printDLL()
# obj2=StackUsingDLL()
# obj2.push(10)
# obj2.push(20)
# # obj2.insertAtEnd(30)
# # obj.insertAtEnd(40)



# #Implementing Stack using queue
# #Tc= o(1) And SC=o(n)
# class Node:
#     def __init__(self, value):
#         self.data = value
#         self.prev = None
#         self.next = None


# class StackUsingDLL:
#     def __init__(self):
#         self.top = None

#     def push(self, x):
#         new_node = Node(x)

#         if self.top is None:
#             self.top = new_node
#         else:
#             new_node.prev = self.top
#             self.top.next = new_node
#             self.top = new_node

#     def pop(self):
#         if self.top is None:
#             return "Stack is empty"

#         popped = self.top.data

#         if self.top.prev is None:
#             self.top = None
#         else:
#             self.top = self.top.prev
#             self.top.next = None

#         return popped

#     def peek(self):
#         if self.top is None:
#             return "Stack is empty"
#         return self.top.data

#     def is_empty(self):
#         return self.top is None


# stk = StackUsingDLL()

# stk.push(100)
# stk.push(200)
# stk.push(300)
# stk.push(400)

# print(stk.peek())
# print(stk.pop())
# print(stk.pop())
# print(stk.peek())

# stk.push(5)

# print(stk.peek())
# print(stk.pop())
# print(stk.pop())
# print(stk.pop())
# print(stk.pop())



# #check valid parenthesis using stack(builtin)
# #tc=O(n) and sc=O(n)

# def isValid(s):
#     stack = []

#     for ch in s:

#         if ch in "({[":
#             stack.append(ch)

#         else:
#             if not stack:
#                 return False

#             top = stack.pop()

#             if ch == ')' and top != '(':
#                 return False

#             elif ch == '}' and top != '{':
#                 return False

#             elif ch == ']' and top != '[':
#                 return False

#     return len(stack) == 0


# print(isValid("()"))
# print(isValid("()[]{}"))
# print(isValid("(]"))
# print(isValid("([)]"))
# print(isValid("{[]}"))



# #check valid parenthesis withou builtin fun(dll)
# #tc=O(n) and Sc=O(n)
# class Node:
#     def __init__(self, value):
#         self.data = value
#         self.prev = None
#         self.next = None
# class Stack:
#     def __init__(self):
#         self.top=None
#     def push(self, x):
#         new_node = Node(x)
#         if self.top is None:
            
#             self.top=new_node
#         else:
#             new_node.prev=self.top
#             self.top.next=new_node
#             self.top=new_node
#     def pop(self):
#         if self.top is None:
#             return None
#         removed=self.top.data
#         if self.top.prev is None:
#             self.top=None
#         else:
#             self.top = self.top.prev
#             self.top.next=None
#         return removed
#     def is_empty(self):
#         return self.top is None
# def isValid(s):
#     stack=Stack()
#     for ch in s:
#         if ch == '(' or ch == '{'  or ch == '[':
#             stack.push(ch)
#         else:
#             if stack.is_empty():
#                 return False
#             top=stack.pop()
#             if ch == ')' and top != '(':
#                 return False
#             elif ch == '}' and top !='{':
#                 return False
#             elif ch == ']' and top !='[':
#                 return False
#     return stack.is_empty()
# print(isValid("()"))
# print(isValid("(){}[]"))
# print(isValid("(]"))
# print(isValid("([)]"))
# print(isValid("{[]}"))


#Optimal
def isValid(self,s:str) -> bool:
    stack=[]
    for bracket in s:
        if bracket =="(" or bracket =="{" or bracket =="[":
            stack.append(bracket)

        else:
            if len(stack) == 0:
                return False
            ch=stack.pop()
            if(
                (bracket ==")" and ch=="(")
                or (bracket =="}" and ch=="{") 
                or (bracket =="]" and ch=="[")
            ):
                continue
            else:
                return False
    return len(stack)==0
print(isValid("()"))
print(isValid("(){}[]"))
print(isValid("(]"))
print(isValid("([)]"))
print(isValid("{[]}"))