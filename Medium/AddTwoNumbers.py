# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # very bad solution, but it works
        def listnode_to_list(head):
            result = []
            current = head
            while current:
                result.append(current.val)
                current = current.next
            return result

        l1 = listnode_to_list(l1)
        l2 = listnode_to_list(l2)
        num1 = ''
        for i in range(len(l1) - 1, -1, -1):
            num1 = num1 + str(l1[i])
            print(num1)

        def list_to_listnode(arr):
            if not arr:
                return None

            head = ListNode(arr[0])
            current = head
            for val in arr[1:]:
                current.next = ListNode(val)
                current = current.next
            return head

        num2 = ''
        for i in range(len(l2) - 1, -1, -1):
            num2 = num2 + str(l2[i])

        result = int(num1) + int(num2)
        result_list = []

        for i in range(len(str(result)) - 1, -1, -1):
            result_list.append(int(str(result)[i]))

        return list_to_listnode(result_list)

