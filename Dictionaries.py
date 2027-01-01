# DICTIONARIES FUNCTION /METHODS:
# 1.get(): WE HAVE TO MENTION KEY IT WILL GIVE PARTICULAR OUTPUT FOR THAT KEY
dict1={"name":"farhin","qualification":"mba","age":21}
print(dict1.get("name"))
print(dict1.get("qualification"))
print(dict1.get("age"))
# 2.KEYS(): WE WILL GET ALL THE KEYS FROM LIST
print(dict1.keys())
# 3.Values(): WE WILL GET ALL VALUES FROM LIST
print(dict1.values())
# 4.POP():REMOVE SPECIFIC VALUES FROM LIST
print(dict1.pop("age"))
print(dict1)
# # 5.POPITEM(): REMOVE SPECIFICALLY LAST INDEXING
print(dict1.popitem())
print(dict1)
# 6.UPDATE(): WE CAN ADD VALUES INSIDE THE LIST 
print(dict1.update({"fruit":"pineapple"}))
print(dict1)
s1="photosynthesis"
print(s1[0:5])
print(s1[0:4])
print(s1[0:11:2])
print(s1[0:13:2])
print(s1[0:13:3])
print(s1[ :8])
print(s1[4: ])
print(s1[ : ])
