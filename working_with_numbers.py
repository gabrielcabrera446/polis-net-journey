counter = 0
sumatory = 0
positive = 0
negative = 0
print("Please type in integer numbers. Type in 0 to finish.")
number = int(input("Number: "))
while number != 0:
    counter += 1
    sumatory += number
    if number > 0:
        positive += 1
    else:
        negative += 1
    number = int(input("Number: "))
print(f"Numbers typed in {counter}")
print(f"The sum of the numbers is {sumatory}")
print(f"The mean of the numbers is {sumatory/counter}")
print(f"Positive numbers {positive}")
print(f"Negative numbers {negative}")