# Write your solution here
def distinct_numbers (user_list:list):
    sorted_list = sorted(user_list)
    new_list = []
    while len(sorted_list)>0:
        i=0
        current_number = sorted_list[i]
        sorted_list = sorted_list[i+1:]
        while current_number in sorted_list:
            sorted_list = sorted_list[i+1:]
        new_list.append(current_number)
    return new_list
if __name__ == "__main__":
    my_list = [5,6,7,8,8,9,9,5]
    print(distinct_numbers(my_list)) # [1, 2, 3]