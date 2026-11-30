def say_hello():
    print("Привет,   я Claude Code")
say_hello()

def say_hello_to(name):
    print(f"Привет, {name}.")
say_hello_to("Дмитрий")
say_hello_to("Варвара")
say_hello_to("Анастасия")

def add(a, b):
    return a + b
add(10, -4)
result = add(10, -4)
print(result)

def square(a):
    return a * a
result = square(-3)
print(result)

def is_even(number):
    return number % 2 == 0
result = is_even(-12)
print(result)

def biggest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
print(biggest(5, 3, 9))

def next_age(age):
    return age + 1
result = next_age(0)
print(result)

def price_with_discount(price):
    if price >= 100:
        return price * 0.90
    elif price >= 50:
        return price * 0.95
    else:
        return price
print(price_with_discount(120))

def count_to(n):
    for number in range(1, n + 1):
        print(number)
count_to(5)
count_to(1)
count_to(0)

def sum_to(n):
    total = 0
    for number in range(0, n + 1):
        total = total + number
    return total
print(sum_to(100))