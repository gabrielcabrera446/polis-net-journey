# Write your solution here
def greatest_number(x1,x2,x3):
    greater = x1
    if x2>x1:
        greater = x2
        if x3>x2:
            greater = x3
    elif x3>x1:
        greater = x3
        if x2>x3:
            greater = x2
    return greater
# You can test your function by calling it within the following block
if __name__ == "__main__":
    greatest = greatest_number(5, 4, 8)
    print(greatest)