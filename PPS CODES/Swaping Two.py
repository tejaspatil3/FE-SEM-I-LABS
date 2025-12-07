a=int(input("Enter First Value"))
b=int(input("Enter Second Value"))
print("\n")
print("Old values of a,b are\n")
print(a,",",b)
#Using temp
t=a
a=b
b=t
print("New values (using temp)of a,b are\n")
print(a,",",b)

#Without temp
a=a-b
b=a+b
a=(a-b)/(- 1)
print("New value of a,b are\n")
print(a,",",b)
