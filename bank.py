class BankAccount:
    def __init__(self, account_number, account_name, balance):
          self.account_number = account_number
          self.account_name = account_name
          self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Invalid amount entered")

    def withdrawal(self, amount):
        if amount < 0:
            print("Invalid amount entered")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print(f"Amount withdrawn: {amount}, new balance: {self.balance}")
    def display_info(self):
           print(f"account no:{self.account_number}")
           print(f"account balance:{self.balance}")
           print(f"account holder:{self.account_holder}")
           print(f"amount:{self.amount}")
    #enter account name and account number and balance and amount to deposit or withdrawna
name=input("enter account name:")
acc_no=int(input("enter account number:"))
account=BankAccount(acc_no,name,0)

while True:
    print("1.DEPOSIT")
    print("2.WITHDRAW")
    print("3.CHECK BALANCE")
    print("4.DISPLAY ACCOUNT INFO")
    print("5.EXIT")
    
    choice=int(input("enter your choice:"))
    if choice==1:
        amount=float(input("enter amount to deposit:"))
        account.deposit(amount)
    elif choice==2:
        amount=float(input("enter amount to withdraw:"))
        account.withdrawal(amount)
    elif choice==3:
        print(f"current balance: {account.balance}")
    elif choice==4:
        account.display_info()
    elif choice==5:
        print("thank you for using our banking system!")
        break