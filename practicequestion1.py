# prime or composite number
# num = int(input("Enter a number"))
# if num <=1:
#     print("The number is neither prime nor composite")

# else:
#     for i in range(2,int(num**0.5 + 1)):
#         if(num % i) == 0:
#             print(f"{num} is a composite number")
#             break

#         else:
#             print(f"{num} is a prime number")

#python program to find area of triangle/rectangle
def get_area(shape):
    shape = shape.lower()
    match shape:
        case "triangle":
            base = float(input("Enter base of a triangle"))
            height = float(input("Enter height of a triangle"))
            area = 0.5 * base * height
            print(f"The area of the triangle is {area}")
        case "rectangle":
            length = float(input("Enter length of a rectangle"))
            width = float(input("Enter width of a rectangle"))
            area = length * width
            print(f"The area of the rectangle is {area}")
        case _:
            print("Invalid shape")

choice = input("Enter the shape you want to calculate area for (triangle/rectangle) : ")
area = get_area(choice)
