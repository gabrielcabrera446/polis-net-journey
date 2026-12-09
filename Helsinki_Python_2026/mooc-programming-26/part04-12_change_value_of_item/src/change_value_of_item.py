# Write your solution here
list1 = [1,2,3,4,5]
while True:
    index = int(input("Index: "))
    if index == -1:
        break
    New_Value = int(input("New Value: "))
    list1[index] = New_Value
    print(list1)
