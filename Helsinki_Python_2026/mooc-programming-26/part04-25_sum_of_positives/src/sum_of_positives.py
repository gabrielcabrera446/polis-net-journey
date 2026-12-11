# Write your solution here
def sum_of_positives (user_list:list):
    sum = 0
    for i in range(0,len(user_list)):
        if user_list[i]>0:
            sum+=user_list[i]
    return sum
if __name__ == "__main__":
    my_list = [1, -2, 3, -4, 5]
    result = sum_of_positives(my_list)
    print("The result is", result)