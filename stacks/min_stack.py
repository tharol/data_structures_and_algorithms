
class MinStack:

    def __init__(self):
        self.stack = []

    def push(self,val):
        if self.stack:
           
            minimum = min(val,self.stack[-1][1])
        else:
            minimum = val

        self.stack.append((val,minimum))
        return

    def pop(self):
        if self.stack:
            val,minimum = self.stack.pop()
            
 
    
    def get_min(self):
        if self.stack:
            return self.stack[-1][1]
        else:
            return None
    
    def top(self):
        if self.stack:
            return self.stack[-1][0]
        else:
            return None

if __name__ =='__main__':

    s = MinStack()
    s.push(5)
    s.push(3)
    s.push(7)
    print(s.get_min())   # 3
    s.pop()     # removes 7
    s.pop()      # removes 3
    print(s.get_min())   # 5
    print(s.top())  