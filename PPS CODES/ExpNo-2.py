#Python Program for list

#Create List

List1=[]

num=int(input("Enter how many numbers you want to add to the list="))

#Using for Loop

for i in range(num):
	number=int(input("Enter the number you want to add to the list one at a time-"))
	List1.append(number)

#calculating Max, Min,Sum, Average

max_number=max(List1)

min_number=min(List1)

Sum_of_numbers=sum(List1)

average=Sum_of_numbers/num

#Print the result

print("complete List is ",List1)

print("Maximum number from list",max_number)

print("Minimum number from list= ",min_number)

print("Sum of numbers in the list",Sum_of_numbers)

print("Average of numbers in list",average)

#End of Program