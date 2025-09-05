#Mini CALCULATOR(+,-,*,/)

while True:
	print("\nOptions")
	print("Enter 'add' for addition")
	print("Enter 'sub' for subtraction")
	print("Enter 'mul' for multiplication")
	print("Enter 'div' for division")
	print("Enter 'quit' to end the process")
	
	user_input=input(": ").lower()
	
	if user_input=="quit":
		break
	
	elif user_input in ("add","sub","mul","div") :
		num1=float(input("Enter number 1: "))
		num2=float(input("Enter number 2: "))
		
		if  user_input=="add":
			print(f"Result: {num1 + num2}")
		elif  user_input=="sub":
			print(f"Result: {num1 - num2}")
		elif  user_input=="mul":
			print(f"Result: {num1 * num2}")
		elif  user_input=="div":
			if num2!=0:
				print(f"Result: {num1/num2} ")
			else:
				print("cannot divide by zerO")
		else:
			print("invalid input!")
	else:
		print("invalid input! please choose a valid option.")

#code ends
