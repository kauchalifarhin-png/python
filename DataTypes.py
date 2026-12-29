# Datatypes of python 
# IMMUTABLE DATATYPE(IN WHICH DATA CANNOT BE CHANGED)
# 1.STRING
name = "Farhin"
print(name)
print(type(name))
# 2.INT
num1 = 10
print(num1)
print(type(num1))
# 3.FLOAT
num2 = 35.4
print(num2)
print(type(num2))
# 4. BOOLEAN
bool1 = True
print(bool1)
print(type(bool1))
# 5.TUPLE
tup1 = (1,2,3,9.5,"hi",(1.1,1.2,1.3))
print(tup1)
print(type(tup1))
# 6.COMPLEX
c1 = 1+2j
print(c1)
print(type(c1))

# MUTABLE DATATYPE(IN WHICH DATA CAN BE CHANGED)
# 1.LIST
list1 = [1,2,3,9.5,"hi",[1,6,7]]
print(list1)
print(type(list1))
# 2.DICTIONARIES(KEY+VALUE)
dict1 = {"Name":"Farhin" , "Age" : 21 , "Course" : "DA/DS"}
print(dict1)
print(type(dict1))
# 3.SET
set1 = {2,4,6,8}
print(set1)
print(type(set1))

# 1.STRING(IMMUTABLE)
str1 = "python"
print(str1)
print(str1[0])
print(str1[1])
print(str1[2])
print(str1[3])
print(str1[4])
print(str1[5])

# 2.LIST(MUTABLE)
l1 = [2,6,8,9]
print(l1)
print(l1[0])
print(l1[1])
print(l1[2])
print(l1[3])

l2 = ["farhin",True,17,[1,2,3],5]
print(l2[0])
print(l2[1])
print(l2[2])
print(l2[3])
print(l2[4])

#  DICTIONARIES(MUTABLE)
dict1 = {"name": "Farhin",
         "Age" : 21,
         "Qualification" : "MBA",
         "Fruit" : ["Mango" , "Pineapple"],
         "Activities" : { "Location" : "Kharghar" ,
         "Hobbies" : ["travelling" , "watching tv", "studies"]}}
print(dict1)
print(dict1["name"])
print(dict1["Age"])
print(dict1["Qualification"])
print(dict1["Fruit"])
print(dict1["Activities"])
print(dict1["Activities"]["Location"])
print(dict1["Activities"]["Hobbies"])
print(dict1["Activities"]["Hobbies"][0])
print(dict1["Activities"]["Hobbies"][1])
print(dict1["Activities"]["Hobbies"][2])

  #  1. STRING (MAKING CHANGES)
str2 = "python"
print(str2)
# str2[0] ="w" (IT WILL GIVE ERROR BCZ WE CANT CHANGED SPECIFIC VALUE FROM DATA IN MEMORY ALLOCATION)
#  BUT WE CAN CHANGE DATA LIKE str2 = java IT CAN BE CHANGED IN MEMORY ALLOCATION
str2 ="java"
print(str2)

# 2.LIST (Mutable PART 1)
list1  = [1,2,3]
list2 = list1
print(list1)
print(list2)
# BUT WHAT IF WE CHANGE OUR DATA
list1 = "hello"
print(list1)
print(list2)
#  we changed l1 data in memory allocation so only l1  reference location can be change not l2
# PART 2
list1 = [1,2,3]
list2 = list1
list1[0] = 33 
print(list1)
print(list2)
# BOTH VALUES WILL GET CAHNGED BUT ONLY AT (0) POSITION REMAINING EVERYTHING WILL BE SAME 
# BOTH L1&L2 GET CHANGED AT SAME TIME BCZ IN MUTABLE DATATYPE REFERENCE LOCATION IS NOT GETTING CHANGED IT REMAIN ON SAME PLACE JUST VALUE GET CHANGED 
