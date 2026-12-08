# Copy here code of line function from previous exercise
def line (length, char):
    if char == "":
        print("*"*length)
    else:
        print(char[0]*length)
def triangle(size):
    side = 1
    while side <= size:
        line(side, "#")
        side+=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    triangle(5)
