#class
# class MyClass:
#     year = 2026
#     def my_name(self,my_name):
#         print("My name is : ",my_name)

# new_object = MyClass()
# # print(new_object.year)
# # print(type(new_object))
# # new_class = MyClass()
# # print(type(new_class))
# new_object.my_name("Lynx")



# class MyClass:
#     year = 2026
#     def __init__(self):
#         print(self)
#         print("My name is Lynx")
# new_object = MyClass()

# class MyClass:
#     year = 2026
#     def __init__(self,my_name):
#         self.name = my_name
#         print(self.name)
    
#     def introduce_me(self):
#         print(f"My name is {self.name}")
# new_object = MyClass("Lynx")
# new_object.introduce_me


#CLass Attributes vs Instance Attributes
# class HumanSpecies:
#     species = 'Sapiens'
#     def my_name(self,my_name):3
#         print(f"Human's name is {my_name}")

# krit_obj = HumanSpecies()
# krit_obj.my_name("Lynx")



#Constructors

# class HumanSpecies:
#     species = "Sapiens"

    
#     def __init__(self, my_name):
#         self.my_name = my_name

    
#     def display(self):
#         print(f"Human's name is {self.my_name}")
#         print(f"Species is {HumanSpecies.species}")



# krit_obj = HumanSpecies("Lynx")


# krit_obj.display()



#using str method to print object
# class HumanSpecies:
#     species = "Sapiens"
 
#     def __init__(self, my_name):
#         self.my_name = my_name

#     def __str__(self):
#         return f"Human's name is {self.my_name}\nSpecies is {HumanSpecies.species}"

# krit_obj = HumanSpecies("Lynx")
# print(krit_obj)


#inheritance
# class Animal:
#     def __init__(self):
#         print("This animal eats food")

# class Dog(Animal):
#     def __init__(self):
#         super().__init__()
#         print("This dog barks")

# animal = Animal()
# dog = Dog()

#encapsulation
class Animal:

    def __init__(self):
        
        self.__food = "food"

    
    def show_food(self):
        print(f"This animal eats {self.__food}")


class Dog(Animal):

    def __init__(self):
        super().__init__()

        
        self.__sound = "barks"

    
    def show_sound(self):
        print(f"This dog {self.__sound}")



animal = Animal()
dog = Dog()


animal.show_food()
dog.show_food()
dog.show_sound()