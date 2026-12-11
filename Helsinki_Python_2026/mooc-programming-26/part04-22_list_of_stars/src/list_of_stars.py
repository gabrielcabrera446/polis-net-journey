# Write your solution here
def list_of_stars(my_list:list):
    for i in range(0,len(my_list)):
        print("*"*my_list[i])
if __name__ == "__main__":
    list_of_stars([2,3,4,5])
