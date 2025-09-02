
# Part 1

import math
name = "Quinn Schweigert"
age = 20
height = 5.5
favorite_color = "Blue"
print(name)
print(age)
print(height)
print(favorite_color)
print(name,',', age,',', height,',', favorite_color,'.')
#It does add a space between the variables
print(f"Hello: {name} my favorite color(s) is {favorite_color}!")
print(f"""
Name: {name}
Age: {age}
""")
radius = 5
circle_area = math.pi * radius**2
print(round(circle_area, 1))

# Part 2

sqrt_age = math.sqrt(age)
print( sqrt_age)
sin_ht = math.sin(height)
cos_ht = math.cos(height)
print(f"""
sin of height: {sin_ht}
cos of height: {cos_ht}""")

# Part 3

sum_age = age + 5
difference_height = height - 4
product_age_height = age * height
quotient_height = height / 2
age_power2 = age**2
print(f"""
The sum of age and 5 is: {sum_age}
The difference of height and 4 is: {difference_height}
The product of age and height is: {product_age_height}
The quotient of height and 2 is: {quotient_height}
Age to the power of 2 is: {age_power2}""")

# Part 4

user_input = int(input("Type a temperature value in Fahrenheit: "))
Celsius = (user_input - 32) * 5 / 9
print(f"The temperature in Celsius is {Celsius:.2f}°")



