l1 = [2,4,3]
l2 = [5,6,4]

num1 = ''
for i in range(len(l1)-1, -1, -1):
    num1 = num1 + str(l1[i])
    print(num1)

num2 = ''
for i in range(len(l2)-1, -1, -1):
    num2 = num2 + str(l2[i])

result = int(num1) + int(num2)
result_list = []

for i in str(result):
    result_list.append(int(i))

print(result_list)


def listnode_to_list(head):
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result
