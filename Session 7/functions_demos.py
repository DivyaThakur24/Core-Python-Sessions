"""Session 7 - Functions: all slide demos in one runnable file.
Section 16 needs basic_math.py in the same folder."""

# ---- 1. What is a function? ----
def greet(name):
    print("Hello,", name)

greet("Asha")

# ---- 2. Why functions? ----
def cyl(h, r):
    return 2 * 3.14 * r * h
def con(l, r):
    return 3.14 * r * l
def post_tax_price(cost):
    return cost + 0.18 * cost

canvas = cyl(10, 2) + con(5, 2)
print("Canvas area:", round(canvas, 2))
print("Payable:", round(post_tax_price(canvas * 500), 2))

# ---- 3. Creating and calling a function ----
def add_numbers():
    a = 5
    b = 6
    print("The sum of", a, "and", b, "is", a + b)

add_numbers()

# ---- 4. Parameters and arguments ----
def sum_first(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    print("Sum of first", n, "natural numbers is:", total)

num = 5
sum_first(num)

# ---- 5. Argument and parameter: same object? ----
def incr_value(num):
    print("Parameter refers to argument:", num is number)
    num = num + 5
    print("After increment, num is", num)
    print("Still the same object:", num is number)

number = 8
incr_value(number)
print("number is still", number)

# ---- 6. Passing a list ----
def my_mean(values):
    total = 0
    count = 0
    for item in values:
        total = total + item
        count = count + 1
    mean = total / count
    print("The calculated mean is:", mean)

my_mean([1.3, 2.4, 3.5, 6.9])

# ---- 7. String parameters ----
def fullname(first, last):
    name = first + " " + last
    print("Hello", name)

fullname("Gyan", "Vardhan")

# ---- 8. Default parameters ----
def mixed_fraction(num, deno=1):
    remainder = num % deno
    if remainder != 0:
        quotient = int(num / deno)
        print("The mixed fraction =", quotient, "(", remainder, "/", deno, ")")
    else:
        print("The given fraction evaluates to a whole number")

mixed_fraction(17, 2)
mixed_fraction(9)

# ---- 9. Returning a value ----
def calc_pow(number, power):
    result = 1
    for i in range(1, power + 1):
        result = result * number
    return result

answer = calc_pow(5, 4)
print("5 raised to the power 4 is", answer)

# ---- 10. Returning multiple values ----
def calc_area_peri(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter

area, perimeter = calc_area_peri(45.0, 66.0)
print("Area is:", area)
print("Perimeter is:", perimeter)

# ---- 11. Flow of execution ----
print("1. Program starts")

def greet():
    print("3. Inside greet")

print("2. Before the call")
greet()
print("4. After the call")

# ---- 12. Scope: local and global ----
num = 5                       # global variable

def my_func():
    y = num + 5               # local variable
    print("num inside (global):", num)
    print("y inside (local):", y)

my_func()
print("num outside:", num)
# print(y)   # NameError: y exists only inside my_func()

# ---- 13. The global keyword ----
num = 5

def change_num():
    global num                # use the global variable
    print("Accessing num =", num)
    num = 10
    print("num reassigned =", num)

change_num()
print("num outside change_num:", num)

# ---- 14. Built-in functions ----
print(abs(-5.7))
print(divmod(7, 2))
print(max(23, 4, 56), min([1, 2, 3, 4]))
print(sum([2, 4, 7, 3]), len("Patience"))

# ---- 15. Standard library modules ----
import math
import statistics

print(math.ceil(9.7), math.floor(4.5))
print(math.sqrt(144), math.gcd(10, 2))
print(statistics.mean([11, 24, 32, 45, 51]))
print(statistics.mode([11, 24, 11, 45, 11]))

# ---- 16. The from statement ----
from math import ceil, sqrt

value = ceil(624.7)
print(sqrt(value))
print(sqrt(ceil(624.7)))

# ---- 17. Creating your own module ----
import basic_math

print(basic_math.__doc__)
print(basic_math.addnum(2, 5))
print(basic_math.divnum(2, 5))
basic_math.divnum(2, 0)
