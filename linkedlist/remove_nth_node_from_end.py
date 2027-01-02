
class ListNode:

    def __init__(self,val,next=None):

        self.val = val
        self.next = next

    

def remove_nth_from_end(head,n):

    dummy = ListNode(0)
    dummy.next = head

    first = second = head

    while n>0:
        second = second.next
        n = n-1
        
    if second:
        while second.next is not None:
            second =second.next
            first = first.next

        first.next = first.next.next
    else:
        return first.next

    return dummy.next

def print_list(head):
    while head is not None:
        print(head.val)
        head= head.next

print_list(remove_nth_from_end(ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5))))), 2))   # 1 2 3 5
print_list(remove_nth_from_end(ListNode(1), 1))                # (blank)
print_list(remove_nth_from_end(ListNode(1, ListNode(2)), 2))   # 2