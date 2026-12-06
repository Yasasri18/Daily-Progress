#some examples
a=10
b=20
c=a+b
print(c)
print(type(c))

a=10
b=20
c=a>b
print(c)
print(type(c))

print(True+True)
print(True-False)
print(True+False)

#diff types of quotes
x='WELCOME'
y="WELCOME"
z='''HOW
     ARE
         YOU?'''
print(x)
print(y)
print(z)

#TUPLE
x=("Yasasri","Yashu","Yachuu")
print(x)
print(type(x))
print(x[0:2],x[1])
x=()
print(type(x))
#LIST
y=[10,"Rishii krishna","Rishii","Tushii"]
print(y)
print(type(y))
y[0]="Yasasri"
print(y)
#DICTIONARIES
z={100:"Python",101:"Programming",102:"Language"}
print(z)
#SETS
a={1,2,3}
print("Original set:",a)
a.add(4)
print("after adding 4:",a)
a.remove(3)
print("remove adding 3:",a)
a.update([5,6])
print("update set:",a)

OUTPUT:
30
<class 'int'>
False
<class 'bool'>
2
1
1
WELCOME
WELCOME
HOW
     ARE
         YOU?
classes listened by "Yasasri" for 'Python' in a focused way
<class 'str'>
('Yasasri', 'Yashu', 'Yachuu')
<class 'tuple'>
('Yasasri', 'Yashu') Yashu
<class 'tuple'>
[10, 'Rishii krishna', 'Rishii', 'Tushii']
<class 'list'>
['Yasasri', 'Rishii krishna', 'Rishii', 'Tushii']
{100: 'Python', 101: 'Programming', 102: 'Language'}
Original set: {1, 2, 3}
after adding 4: {1, 2, 3, 4}
remove adding 3: {1, 2, 4}
update set: {1, 2, 4, 5, 6}
