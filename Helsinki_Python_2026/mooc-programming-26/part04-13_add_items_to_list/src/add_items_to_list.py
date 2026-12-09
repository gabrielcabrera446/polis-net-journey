# Write your solution here
items = []
number = int(input("How many items: "))
i=1
while number>0:
    value = int(input(f"Item {i}"))
    items.append(value)
    number-=1
    i+=1
print(items)