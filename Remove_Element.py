code = '''
class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(-1)
        current = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        current.next = list1 if list1 else list2
        return dummy.next
'''

with open("021_Merge_Two_Sorted_Lists.py", "w") as f:
    f.write(code)

from google.colab import files
files.download("021_Merge_Two_Sorted_Lists.py")