# STRING FUNCTIONS /METHODS
# 1.CASE CONVERSION: upper(),lower(),capitalized()
n1="farhin"
print(n1.upper())
s1 = "i am learing python"
print(s1)
print(s1.upper())
print(s1.lower())
print(s1.capitalize())
# 2.SEARCHING AND COUNTING:find(),count(),index(),starts with(),ends with(),len()
print(s1.find("python"))
print(s1.count("i"))
print(s1.index("am"))
print(s1.index("python"))
# print(s1.index("I")) - ERROR BCZ ("I") IS NOT PRESENT IMSIDE & IT IS CASE SENSITIVE
print(s1.startswith("i"))
print(s1.startswith("am"))
print(s1.endswith("thon"))
print(s1.endswith("am"))
print(len(s1))
# 3. Strips(),RStrip(),LStrip(),Replace(),Split(),Join()
s2 = " python "
print(s2.strip())
print(s2.lstrip())
print(s2.rstrip())
# REPLACE();
print(s2.replace("python","java"))
s3 = "red,blue,black"
# SPLIT():
print(s3.split(","))
ans="red","blue","black"
print(ans)
print(type(ans))
# JOIN():
s4=["red","blue","black"]
print(" ".join(s4))
print("-".join(s4))
print(type(s4))


