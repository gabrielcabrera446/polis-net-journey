# Write your solution here
my_list = []
number = 0
while True:
    print(f"The list is now {my_list}")
    decision = input("a(d)d, (r)emove or e(x)it: ")
    if decision == "d":
        number+=1
        my_list.append(number)
    elif decision == "r":
        my_list.remove(number)
        number-=1
    elif decision == "x":
        print("Bye!")
        break
