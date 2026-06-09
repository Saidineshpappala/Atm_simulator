
#ATM Simulator:
#Ask user for PIN
print('Hello User!')
pin = int(input('Please enter your pin:'))

#Check if PIN is correct
if pin == 1111:
    print('Welcome, Select the option')
    balance = 1000
    print ("""1.Check Balance 
           2. Withdraw Money 
           3. Deposit Money 
           4. Exit""")
    choice = int(input('select an option:'))
#Show balance
    if choice == 1:
        print("your account balance is", balance)
#Withdraw money
    elif choice == 2:
        withdraw = int(input("Enter amount to withdraw: "))
    
        if withdraw <= balance:
            balance = balance - withdraw
            print (f"withdraw successful. your available balance is {updated}")
        else:
            print ('Insufficient balance')
#Deposit money
    elif choice == 3:
        deposit = int(input("Enter amount to deposit: "))
        balance = balance + deposit
        print ("your available balance is", balance)
#Exit
    elif choice == 4:
        print('Exited, Thankyou')

    else:
        print('invalid')

else:
    print('please enter correct pin')

