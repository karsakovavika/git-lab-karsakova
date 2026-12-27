import math

y = float(input())
k = float(input())
x = float(input())
u = math.e ** y + 7.355 * k ** 2 + (math.sin(x)) ** 2
print(u)

t = float(input())
y = float(input())
z = (2 * t + y * math.cos(t)) / (y + 4.831) ** (1 / 2)
print(z)

b = float(input())
b = 1.3
x = 2.8
a = b ** 3 + abs(b)
c = a ** 2 + b ** (1 / 2)
y = math.e ** x + 5.8 ** c
print(y, c, a)
