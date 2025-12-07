
#Binary Search
#Taking Input List
'''         list1=[]
print("Enter the Number of elements in the list : ")
n1=int(input())
for i in range(n1):
    n2=int(input("Enter data element one by one : "))
    list1.append(n2)

print("INPUT LIST IS : ",list1)

print("Enter the key(Element) you want to find in the list : ",end="")
key=int(input())
n=0
while(n<n1):
    
    for i in list1:
        if (i==key):
            print("The Entered KEy is found at : ",n)
    n+=1

print("Program Terminate")

print("Enter the String")
s=input("\n")
print("\n")
def f1():
   word_list=s.split(" ")
   print("List of words",word_list)
   r1={i:word_list.count(i) for i in set(word_list)}
   print(r1[word_list])

f1()      '''
Row1 = int(input("Enter the number of rows of First matrix1: "))
Column1 = int(input("Enter the number of columns of First matrix1 : "))
print("\n")
matrix1 = [] #Using List for Creating Matrix
for row in range(Row1): #For loop iterating rows
	a1 = [] #Creating Second list for storing columns 
	#and them we will add it to first to get full matrix
	for column in range(Column1): #For loop iterating
		a1.append(int(input("Enter the entries row wise : ")))
	matrix1.append(a1)
	#First Matrix created
#Printing First Matrix
for row in range(Row1):
	for column in range(Column1):
		print(matrix1[row][column], end=" ")
	print()
print("Length of Matrix1",matrix1)