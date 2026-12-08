def line(length,string1):
    if string1 == "":
        print(length*"*")
    else:
        print(length*string1[0])

if __name__ == '__main__':
    line(10,"abc")
