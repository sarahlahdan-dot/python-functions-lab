# Exercise 1: Calculate the area of a triangle

def calculate_area_triangle(base,height):
    area =(base*height)/2
    return area

print('Exercise 1:', calculate_area_triangle(10, 5))

# Exercise 2: Calculate Simple Interest

def simple_interest(principal,rate,time):

    simple_interest= (principal*rate*time)/100

    return simple_interest

print('Exercise 2:', simple_interest(1000, 5, 2))


# Exercise 3: Apply a Discount

def apply_discount(price, discount_percentage):
    discount_amount = (price * discount_percentage)/100
    return price - discount_amount

print('Exercise 3:', apply_discount(100, 25))


# Exercise 4: Convert Temperature

def convert_temperature(temperature, unit):
    if unit.lower() == 'c':
        return (temperature * 9/5) + 32
    elif unit.lower() == 'f':
        return (temperature - 32) * 5/9
    else:
        print("Unit must be 'c' or 'f'")

print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'c'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'f'))


# Exercise 5: Sum to N
#
# Write a function named `sum_to` that takes a single integer n and returns the sum of all integers from 1 to n.
#
# Examples:
# sum_to(6) should return 21.
# sum_to(10) should return 55.
#
# Define the function and then call it below.
def sum_to(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


print('Exercise 5:', sum_to(6))


# Exercise 6: Find the Largest Number

def largest(num1,num2,num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:        return num3

print('Exercise 6:', largest(1, 2, 3))


# Exercise 7: Calculate a Tip

def calculate_tip(amount, percentage):
    tip = (amount*percentage)/100
    return tip

print('Exercise 7:', calculate_tip(50, 20))


# Exercise 8: Calculate Product of Numbers

def product(*args):
    total= 1
    for num in args:
        total *= num
    return total


print('Exercise 8:', product(2, 5, 5))


# Exercise 9: basic calculator

def basic_calculator(num1, num2, operation):
    if operation == 'add':
        return num1 + num2
    elif operation == 'subtract':
        return num1 - num2
    elif operation == 'multiply':
        return num1 * num2
    elif operation == 'divide':
            return num1 / num2
    else:
        return "Invalid operation"



print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))



