#Arithmetic Operators
a = 10
b = 5
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)
OUTPUT:
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
Floor Division: 2
Modulus: 0
Exponent: 100000

#Relational operators
a = 10
b = 5
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
OUTPUT:
False
True
True
False
True
False

#Assignment operators
a = 10
a += 5
print(a)
a -= 2
print(a)
a *= 2
print(a)
a /= 2
print(a)

#logical operators
a = 10
b = 5
print(a > 5 and b < 10)
print(a > 15 or b < 10)
print(not(a > 5))
OUTPUT:
True
True
False

#Bitwise operators
a = 5
b = 3
print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)
OUTPUT:
1
7
6
-6
10
2

#Membership operators
fruits = ["Apple", "Banana", "Mango"]
print("Apple" in fruits)
print("Orange" not in fruits)
OUTPUT:
True
True

#Identity operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a is b)
print(a is c)
print(a is not c)
OUTPUT:
True
False
True

#Unary operators
a = 10
print("Positive:", +a)
print("Negative:", -a)
print("Logical NOT:", not(a > 5))
print("Bitwise NOT:", ~a)
OUTPUT:
Positive: 10
Negative: -10
Logical NOT: False
Bitwise NOT: -11


















