n=int(input("Enter"))
#Using Formula
s=n*(n+1)/2
print("Sum using formula=",s)
#using for
sum=0
for i in range(n+1):
	sum=sum+i
	
print("Sum using for loop=",sum)