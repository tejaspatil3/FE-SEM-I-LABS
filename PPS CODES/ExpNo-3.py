#WAP to Calculate result of a student

marks1=int(input("Enter marks of Engineering Mathematics 1= "))
marks2=int(input("Enter marks of Engineering Chemistry = "))
marks3=int(input("Enter marks of Basic Electronics Engineering = "))
marks4=int(input("Enter marks of Engineering Mechanics = "))
marks5=int(input("Enter marks of Systems in Machanical Engineering = ")) 

#Calculate Aggregate of Student

aggregate=(marks1+marks2+marks3+marks4+marks5)/5

 #if_elif_else Statement (elif for More than 2 Condition

if(marks1<40 or marks2<40 or marks3<40 or marks4<40 or marks5<40):
	print("Not Pass, Work Hard")
elif(aggregate>75):
	print("Grade: You Passed with Distinsion")
elif(aggregate>=60 and aggregate<75):
	print("Grade: You got First Division")
elif(aggregate>=50 and aggregate<60):
	print("Grade: You got Second Division")
else:
	print("Grade: You got Third Division")
print("Aggregate of Student=",aggregate)