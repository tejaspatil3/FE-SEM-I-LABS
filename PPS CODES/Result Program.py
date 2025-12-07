i=1
while(i<=66):
	M1=int(input("Enter M1"))
	bxe=int(input("Enter Bxe"))
	eme=int(input("Enter Eme"))
	sme=int(input("Enter Sme"))
	che=int(input("Enter Che"))
	if(M1>100 or bxe> 100 or eme>100 or sme>100 or che >100):
		print("Enter valid marks <=100")
	elif(M1<40):
		print("Roll No",i,"is Fail in M1")
	elif(bxe<40):
		print("Roll No",i,"is Fail in bxe")
	elif(eme<40):
		print("Roll No",i,"is Fail in eme")
	elif(sme<40):
		print("Roll No",i,"is Fail in sme")
	elif(che<40):
		print("Roll No",i,"is Fail in che")
	else:
	    agg=(M1+bxe+eme+sme+che)/5
	    print("Result Aggregate of Roll No:",i,"is",agg)
	    i=i+1