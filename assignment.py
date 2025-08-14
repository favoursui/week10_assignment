access_menu = "*555#"
details = []
acc_bal = 10000

menu_pin = input("enter ussd code to access top up menu: ")
while True:
	if menu_pin == access_menu:

		print ("welcome to top up menu:\n1. buy airtime\n2. buy data\n3. borrow airtime / data\n4. balance check\n5. exit")

		command = int(input ("enter a command to continue: "))
		if command == 1:
			print("welcome to airtime top up menu\n100\n200\n500\n1000\n5000")
			
			airtime_purchase = int(input("select airtime amount to top up: "))
			
			if acc_bal >= airtime_purchase:
				contact = int(input("enter contact to top up: "))
				acc_bal -= airtime_purchase
				print("airtime purchase success")	
				
				details.append({
				"contact": contact,
				"airtime_amount": airtime_purchase,
				"acc_bal": acc_bal
				})
			else:
				print(details)
				print("insufficient balance")
				
		elif command == 2:
			print("welcome to data top up menu\n1. 500 for 1gb\n2. 900 for 2.5gb\n3. 2500 for 6gb\n4. 3500 for 11gb")
			data_purchase = int(input("select an option to proceed: "))
			if acc_bal >= data_purchase:
				contact = int(input("enter contact for data top up: "))
				acc_bal -= data_purchase
				print("data purchase success")
				details.append({
				"contact": contact,
				"data_cost": data_purchase,
				"acc_bal": acc_bal
				})		
				print(details)
			elif acc_bal < data_purchase:
				print("insufficient balance")
			else:
				print("invalid input")
			
			data = 1
			aitime = 2							
		elif command == 3:
			print("1. borrow airtime\n2. borrow Data")
			borrow = int(input("select an option to continue: "))
			if borrow == 1:
				contact = int(input("enter a contact: "))
				data_borrow = int(input("enter data amount to borrow: "))
				details.append({
				"contact": contact,
				"data borrow amount": data_borrow,
				"data balance": data_borrow
				})		
				print(details)
			elif borrow == 2:
				contact = int(input("enter a contact: "))
				airtime_borrow = int(input("enter airtime amount to borrow: "))
				acc_bal += airtime_borrow
				details.append({
				"contact": contact,
				"airtime borrow amount": airtime_borrow,
				"airtime balance": airtime_borrow
				})		
				print(details)
			else:
				print("invalid input")
				
		elif command == 4:
			print("airtime balance:", acc_balance)	
		elif command == 5:
			print("cancelled")
			break
		else:
			print("command out of range")	
	else:
		print("invalid ussd code")
































