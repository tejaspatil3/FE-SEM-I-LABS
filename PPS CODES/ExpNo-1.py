#WAP to calculate salary of employe
#Take Basic Salary as input 
basic_salary=int(input("Enter basic salary of an employee="))
#Cal HRA
HRA=basic_salary*10/100
#Cal TA
TA=basic_salary*5/100
#Cal total Salary
total_salary=basic_salary+HRA+TA
#Cal Tax
tax=total_salary*2/100
#Cal Net Salay
net_salary=total_salary-tax
#Disply Net Salary
print("Net Salary of Employee=",net_salary)
print("HRA of Employee=",HRA)
print("TA of Employee=",TA)
print("Total Salary=",total_salary)