# rent = 500
# rent = "500"
# print(rent)

# my_string = "Dishan_Shrestha"
# print(my_string.split("_"))
# print(my_string[0 : 6])

# my_string = ' "let\'s learn python",said Jenish '
# print(my_string)

# lunch= 3.
# print(type(lunch))

# a = int(input("Enter a number: "))
# print("The entered number is ",a)

#Variable declaration conventions
# 1. Variable names should be descriptive and meaningful.
# 2. Variable names should not start with a number.
# 3. Variable names should not contain spaces. Use underscores instead.
# 4. Variable names should not be the same as Python keywords.
# Example of valid variable names
# age = 25
# first_name = "John"

# Example of invalid variable names
# 1age = 25 (starts with a number)
# first name = "John" (contains space)

#Operators
# Arithmetic operators: +, -, *, /, %, **, //

# a = 2
# b = 3
# print(a + b)  
# print(a - b)  
# print(a * b)  
# print(a / b)  
# print(a % b)  
# print(a ** b)  
# print(a // b) 

#Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=
# a = 5
# a += 2  # a = a + 2
# print(a)  # Output: 7



#Comparison Operators: ==, !=, >, <, >=, <=
# a = 5
# b = 3
# print(a == b)  # False
# print(a != b)  # True
# print(a > b)   # True
# print(a < b)   # False
# print(a >= b)  # True
# print(a <= b)  # False


#Logical Operators: and, or, not
# a = True
# b = False
# print(a and b) 


#Membership Operators: in, not in
# my_string = "Dishan_Shrestha"
# print("D" in my_string) 
# print("x" not in my_string)


#list
# my_first_list = [1, 2, 3, 4, 5]
# my_second_list = my_first_list
# print(my_first_list)

# my_third_list = [1,2,3,4,5]
# print(my_third_list)
# print(my_first_list is my_second_list)
# print(my_first_list is my_third_list)

#bitwise Operators: &, |, ^, ~, <<, >>
# a = 5
# b = 3
# print(a & b)  # Bitwise AND
# print(a | b)  # Bitwise OR
# print(a ^ b)  # Bitwise XOR
# print(~a)     # Bitwise NOT
# print(a << 1) # Left shift
# print(a >> 1) # Right shift


# my_number = 10
# if(my_number%2 == 0):
#     print("The number is even.")

# elif(my_number%2 == 1):
#     print("The number is odd.")

# else:
#     print("The number is neither even nor odd.")

# my_list = [1, 2, 3, 4, 5]
# # my_list.append(6)
# my_list.insert(0, 0)
# squares = [x**2 for x in my_list if x % 2 == 0]

# print(squares) 


#tuple

my_tuple = (1, 2, 3, 4, 5)
print(my_tuple[0])


#sets
my_set = {1, 2, 3, 4, 5,3}
my_set1 = {3, 4, 5, 6, 7}
print(my_set & my_set1)  # Intersection
print(my_set | my_set1)  # Union
print(my_set - my_set1)  # Difference
print(my_set ^ my_set1)  # Symmetric Difference

