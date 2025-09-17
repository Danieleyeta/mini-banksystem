class BankSystem():
    def __init__(self):
        self.balance = 1000
        
    def  deposit(self):
        confirm_deposit= input("Do you want to deposit? yes/no")
        if (confirm_deposit =="yes"):
            deposit_amount=input("How much do you want to deposit? ")
            self.balance += int(deposit_amount)
            print(" Deposit was successful, You current balance is {}".format(self.balance))
            
    def withdraw(self):
        confirm_withdraw= input("Do you want to withdraw? yes/ no")
        if (confirm_withdraw =="yes"):
            withdraw_amount= int(input("How much do  you want to withdraw?"))
            if (int(withdraw_amount) > self.balance):
                confirm_overdraft = input("You do not have sufficient funds to come this  transaction, would you like to request an overdraft? yes/no")
                if (confirm_overdraft =="yes"):
                    print("You request is been reviewed, and an email will be sent to you shortly")

            else:
                self.balance -= withdraw_amount
                print("You have successfully withdrawn , Your current balance is {}".format(self.balance))
                
bank= BankSystem()
bank.deposit()
bank.withdraw()

