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




