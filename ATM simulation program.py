print("-----ATM SIMULATION PROGRAM------")
correct_pin="1234"
Balance=50000
 #options
pin=input("enter your pin: ")
if pin!=correct_pin:
    print("access denied")
    exit()
else:
    print("Welcome to ATM")
print('1. check your balance')
print('2. withdraw ')
print('3. deposit')

while True:
    
    #you may choose one or more options  
    option=input('enter your choice :')
    
    if option=='1':
        print("your balance is:",Balance)
        break
        
    #if user wants to withdraw    
    elif option=="2":
        amount=int(input("enter  withdraw amount  :"))
        if amount<Balance:
          current_Balance=Balance-amount
          print("your current balance is:",current_Balance)
          print("withdraw successfully")
          break
        else:
            print("insufficient amount in your account")
            break
            
    #if user wants to deposit
    elif option=="3":
        amount=int(input("enter deposit amount :"))
        new_Balance=Balance+amount
        print("your new balance is:",new_Balance)
        print("deposit successfully")
        break
    #if a user enters other option out of these three
    else:
        print("invalid option")
        break
     
        
    