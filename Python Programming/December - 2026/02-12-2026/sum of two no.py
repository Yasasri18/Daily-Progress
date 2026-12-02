//one type
a=int(input("enter a value:"))
b=int(input("enter a value:"))
c=a+b
print("sum of two numbers:",c)

OUTPUT:
enter a value:2
enter a value:3
sum of two numbers:5

//another type
def sum(a, b):
    return a + b
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
print(f"The sum of {a} and {b} is {sum(a, b)}")
