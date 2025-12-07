print("Hello to the World of Programming")
print("First day in Programming Lab\n")

i = 1
C=0
n=int(input("Enter the number"))

while i<=n:
	if (n%i == 0):
		C=C+1
	i=i+1
if (C==2):
	print (n," is prime number")

else:
	print (n, "is composite number")