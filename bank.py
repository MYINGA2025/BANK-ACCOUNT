class BankAccount:
    def __init__(self, account_number, account_holder, balance,amount):
          self.account_number = account_number
          self.account_holder = account_holder
          self.balance = balance
          self.amount=amount
    def deposit(self):
        if self.amount>0:
            self.balance += self.amount
            print(f"Deposited {self.amount}. New balance: {self.balance}")
        else:
            print("invalid amount entered")
    def withdrawal(self):
        if self.amount<0:
              print("insufficient balance")
        elif self.amount>self.balance:
            print("no huge amount like that")  
        else:
            if self.amount<self.balance:
                self.balance-=self.amount
                print(f"amount withdrawan:{self.amount}, new balance:{self.balance}") 
    def display_info(self):
           print(f"account no:{self.account_number}")
           print(f"account balance:{self.balance}")
           print(f"account holder:{self.account_holder}")
           print(f"amount:{self.amount}")
           print("enter amount to deposit or withdraw")
           print("1.deposit")
           print("2.withdraw")
           print("3.exit")
user1=BankAccount(345667,12,9850,3400)
user1.display_info()
user1.deposit()
user1.withdrawal()
#enter input data

