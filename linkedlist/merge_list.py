
class ListNode:

    def __init__(self,val,next=None):
        self.val = val
        self.next = next

def merge_list(list1,list2):

    dummy = ListNode(0)
    tail = dummy

    while list1 is not None and list2 is not None:
        if list1.val <=list2.val:
            tail.next = list1
            list1 = list1.next

        else:
            tail.next = list2
            list2 = list2 .next

        tail = tail.next
        
    tail.next = list1 if list1 is not None else list2   # attach the rest
    return dummy.next

def print_list(head):

    while head is not None:

        print(head.val)

        head = head.next


# 1. alternating values → 1 2 3 4 5 6
print_list(merge_lists(ListNode(1, ListNode(3, ListNode(5))),
                       ListNode(2, ListNode(4, ListNode(6)))))

# 2. duplicates → 1 1 2 3 4 4
print_list(merge_lists(ListNode(1, ListNode(2, ListNode(4))),
                       ListNode(1, ListNode(3, ListNode(4)))))

# 3. both empty → prints nothing
print_list(merge_lists(None, None))

# 4. first list empty → 1 2
print_list(merge_lists(None, ListNode(1, ListNode(2))))

# 5. different lengths → 1 2 3 5
print_list(merge_lists(ListNode(5),
                       ListNode(1, ListNode(2, ListNode(3)))))