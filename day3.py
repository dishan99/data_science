#dictionary

# subject_dictionary = {
#     "dot_net" : "Sunil",
#     "CN" : "Susan",
#     "Python" : "Suresh",
#     "C" : "Sita"
# }
# print(subject_dictionary["dot_net"])

# print(subject_dictionary.get("CN"))

# for value in subject_dictionary.values():
#     print(value)     






#loops
# i = 0
# while i <= 5:
#     print(i) 
#     i += 1

# print(help(range))

# print(list(range(0,5)))

# for i in range(0,5,3):
#     print(i)


# squares = [x**2 for x in range(1,21)]
# print(squares)


#functions

# def function():
#     print("This is a function.")
# function()

# def function_return():
#     return("Hello world")
# print(function_return())

# def greet(name = "Guest"):
#     print(f"Hello {name}")
# greet()
# greet("Sanam")

# def difference(a,b):
#     return a - b
# print(difference(5,6))



#args and kwargs
# def last_participant(name,*args,**kwargs):
#     print("The instructor is ",name)
#     print("The last participant is",args[-1])
#     print("The principal is ", kwargs)

# last_participant(
#     "Anish",
#     "Shyam",
#     "ritesh"
# )


# def square(x):
#     print(x*x)
# square(5)
   



#lambda function 

# def square_number(initial_number):
#     return initial_number ** 2
# print(square_number(5))
# square_lambda = lambda x: x ** 2
# print(square_lambda(5))