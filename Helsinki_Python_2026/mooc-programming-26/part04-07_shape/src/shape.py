# Copy here code of line function from previous exercise and use it in your solution
def line (length, char):
    if char == "":
        print("*"*length)
    else:
        print(char[0]*length)

def shape(width,char1,height,char2):
    size = 1
    while size <= width:
        line(size,char1)
        size+=1
    while height >0:
        line(width,char2)
        height-=1
# You can test your function by calling it within the following block
if __name__ == "__main__":
    shape(5, "x", 2, "o")