# Copy here code of line function from previous exercise
def line (length, char):
    if char == "":
        print("*"*length)
    else:
        print(char[0]*length)
def square_of_hashes(size):
    c = size
    while c > 0:
        line(size, "#")
        c-=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    square_of_hashes(5)
