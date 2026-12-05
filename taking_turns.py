number = int(input("Please type in a number: "))
i = number
j = 1
if number%2==0:
    while i!=j and i>number/2:
        print(j)
        print(i)
        i-=1
        j+=1
else:
    while i!=j:
        print(j)
        print(i)
        i-=1
        j+=1
    print(j)