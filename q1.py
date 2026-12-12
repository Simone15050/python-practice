#  function that returns the largest number in a list, without using max()

def largest_number(numbers):
    if numbers == []:
        return None
    print(numbers)
    max_num = numbers[0]
    for val in numbers:
        if max_num < val:
            max_num = val
    return max_num

my_list = [5,  1 , 2]
print("the largest number is:", largest_number(my_list))

my_list = [1, 2, 5]
print("the largest number is:", largest_number(my_list))

my_list = [1, 5, 2]
print("the largest number is:", largest_number(my_list))

my_list = [-4, -2, -9]
print("the largest number is:", largest_number(my_list))

print(largest_number([]))

# used python lists and python for loops on w3schools for help