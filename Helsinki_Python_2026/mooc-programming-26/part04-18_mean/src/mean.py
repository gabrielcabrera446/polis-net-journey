# Write your solution here
def mean(my_list:list):
    addition = 0
    i = 0
    while True:
        if i == len(my_list):
            return addition/len(my_list)
        addition+=my_list[i]
        i+=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    my_list = [3, 6, -4]
    result = mean(my_list)
    print(result)