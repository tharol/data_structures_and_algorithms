
class ListNode:

    def __init__(self,val,next=None):

        self.val = val
        self.next = next


def reverse_list(current):

    temp = None

    while current is not None:
        nxt = current.next
        current.next = temp
        temp = current
        current = nxt

    return temp

def print_list(head):

    while head!=None:
        print(head.val)
        head = head.next

print_list(reverse_list(ListNode(1, ListNode(2, ListNode(3)))))   # 3 2 1

    