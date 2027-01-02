
class ListNode:

    def __init__(self,val,next=None):

        self.val = val
        self.next = next

    

def has_cycle(head):

    visited = set()
    if head is None:
        return False
    while head.next!=None:
        if head in visited: 
            return True

        visited.add(head)
        head = head.next
    
    return False
# test with a cycle
a, b, c, d = ListNode(1), ListNode(2), ListNode(3), ListNode(4)
a.next, b.next, c.next, d.next = b, c, d, b
print(has_cycle(a))                              # True

# test without a cycle
print(has_cycle(ListNode(1, ListNode(2))))       # False
print(has_cycle(ListNode(1)))                    # False
print(has_cycle(None))            
print(has_cycle(ListNode(5, ListNode(5, ListNode(7)))))   # no cycle, but prints True