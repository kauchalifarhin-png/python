# OPERATORS 
# 1.ARITHEMATIC OPERATORS
a =10
b=5
a=b 
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
print(a%b)
#  2.COMPARISON OPERATORS(==,>,<,>=,<=,!=)
x=15
y=20
print(x==y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)
print(x!=y)
print(x)
print(y)
# 3.LOGICAL OPERATORS(AND,OR,NOT)
age= 18
document="aadhar"
# AND:BOTH CONDITIONS SHOULD BE TRUE
print(age>=18 and document=="aadhar")
# OR: AT LEAST ONE CONDITION SHOULD BE TRUE
print(age>=18 or document =="pan")
print(age>=18 and document=="pan")
# 4.ASSIGNMENT OPERATOR:(=)
a="farhin"
x=15
y=10
x=y
print(x)
print(x==y)
print(a)
# 5.IDENTITY OPERATORS:(IS,IS NOT)
# SAME DATA STORE ONLY ONE TIME IN MEMORY 
a=10
b=10
# LIST:EVERYTIME DATA STORES AT DIFFERENT REFERENCE LOCATION IN MEMORY WHEATHER DATA IS SAME OR DIFFERENT
l1=[1,2,3]
l2=[1,2,3]
z=10
y=x
print(x is y)
print(z is x)
print(y is z)
print(a==b)
print(l1==l2)
print(a is b)
print(l1 is l2)
# 6.MEMBERSHIP OPERATORS:(IN ,NOT IN)
l1=["Apple","Mango","Pineapple"]
s1="farhin"
print("Apple" in l1)
# IT IS CASE SENSITIVE WE CANT CHANGED SMALL LETTERS WITH CAPITAL LETTER BCZ EVERY LETTER HAVE DIFFERENT BYTE CODES IN PYTHON
print("mango" in l1)
print("f" in s1)
# 7.BITWISE OPERATORS:(BINARY CODES)
a=5
b=3
print(a|b)
print(a&b)