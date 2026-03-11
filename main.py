# ***************NOTES********************
# def add(a, b):
#     return a + b
# addition_sum = add(2, 5)
# print(addition_sum)


# def add_two_nums(num_one, num_two):
#     total = num_one + num_two
#     return total
# print (add_two_nums(5, 9))


# def is_num_even(num):
#     if num % 2 == 0:
#         print("hooray")
#         return "bananas"
# user_num = int(input("Please enter a number: "))
# print(is_num_even(user_num))


# *************EXERCISE*********************
# My attempt that worked to print 16, but didn't write out "2 times 8 is 16"
# def multiply(a, b):
#     return a * b
#     print(f'{a}{b} is {product}')
# product = multiply(2, 8)


# *****Example of where to start for the exercise****
# def my_function():
#     return "hello"
# print(my_function())


# What I came up with, with Michael and Braxton
# def multiply(a, b):
#     product = a * b
#     return f"{a} times {b} is {product}"
# print(multiply(5, 12))


# Heydar's
# def multiply_two_num(num_1, num_2):
#     total = num_1 * num_2
#     print(f'{num_1} times {num_2} is {total}')
# multiply_two_num(4,3)

# ***OR*******
# def multiply_two_num(num_1, num_2):
#     total = num_1 * num_2
#     return f'{num_1} times {num_2} is {total}'
# print(multiply_two_num(4,3))



# *****************10.2 NOTES*************************
# my attempt.....forgot that the exercise said "define a function", which is why you would do it like the class example down below.
# my_list = [1, 56, 12, 98, 27, 34, 105, 62]
# max_value = max(my_list)
# print(max_value)

# # stephani's example
# def max_from_list(numbers):
#     return max(numbers)
# print(max_from_list([4, 7, 1, 8, 6]))

# # heydar's example
# def my_numbers(a, b, c, d):
#     max_num = a
#     if b > max_num:
#         max_num = b
#     if c > max_num:
#         max_num = c
#     if d > max_num:
#         max_num = d
#     return max_num

# mxa_num = my_numbers(12, 34, 3, 50)
# print(mxa_num)


# ****pass by reference**********
# def add_one(num):
#     num = num +1
#     return num
# my_num = 2
# print(my_num)
# print(add_one(my_num))
# print(my_num)



# def append_one(lst):
#     lst.append(1)
#     return lst
# my_list = [5, 4, 3, 2]
# print(my_list)
# print (append_one(my_list))
# print(my_list)



def count_letter(letter, phrase):
    count = 0
    for char in phrase:
        if char == letter:
            count += 1
    return count
print (count_letter(phrase='alive parrot', letter='a'))


# Return the item function to the function caller

# Return end the function. Sof if you want to print something the print statement has to be a bove the return statement.

# You can't have multiple return. You can put multiple return in your code, but the function will stop at the first return if it can actually return something. 
# If it can't then it moves to the next return.