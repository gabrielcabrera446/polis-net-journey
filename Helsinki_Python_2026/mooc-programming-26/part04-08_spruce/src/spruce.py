# Write your solution here
def spruce(size):
    print("a spruce!")
    empty = size-1
    count = 1
    while empty >= 0:
        print(" "*empty+"*"*count)
        count+=2
        empty-=1
    print(" "*(size-1)+"*")
# You can test your function by calling it within the following block
if __name__ == "__main__":
    spruce(5)