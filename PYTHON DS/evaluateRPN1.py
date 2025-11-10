from typing import List 

def evaluateRPN(self,tokens: List[str])->int:
    stack =[]
    for c in tokens:
        if c =="+":
            stack.append(stack.pop() +stack.pop())
            
        if c =="-":
            a= stack.pop()
            b = stack.pop()
            stack.append (a-b)
        if c =="*":
            stack.append(stack.pop() *stack.pop())
        if c =="/": 
            a= stack.pop()
            b=stack.pop()
            stack.append(int(float(b)/a))
        else:
            stack[0]       