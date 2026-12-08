# Copy here code of line function from previous exercise
def line (length, char):
    if char == "":
        print("*"*length)
    else:
        print(char[0]*length)
def square(size, character):
    side = size
    while side >0:
        line(size, character)
        side -= 1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    square(5, "x")