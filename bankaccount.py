class BalanceException(Exception):
    pass

class BankAccount:
    def __init__(self, initial_Amount , account_name) :
        self.balance = initial_Amount
        self.name = account_name
        print(f"\n\nAccount successfully created \n Account '{self.name}' \n Balance = $ {self.balance :.2f} ")

    def getBalance(self):
        print(f"\n Account '{self.name}'  has a balance of ${self.balance :.2f} ")

    def deposit(self,amount):
        self.balance = self.balance + amount
        print(f"\n Account '{self.name}'  has a balance of ${self.balance :.2f} ")

    def viableTransaction(self, amount):
        if self.balance >= amount :
            return
        else:
            raise BalanceException(f"\n Transaction interrupted \n  Sorry , Account '{self.name}' only has $ {self.balance} in the account ")
    
    def withdraw(self , amount ):
        try :
            self.viableTransaction(amount)
            self.balance = self.balance - amount
            self.getBalance()

        except BalanceException as error :
            print(f" \n Withdrawal incomplete : {error}")

    def transferFunds(self , amount , account ) :
        try :
            print("\n ******************\n\n Beginning Transfer ... 🚀🚀")
            self.viableTransaction(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print("\n Transfer complete ✅✅✅\n\n ******************\n\n")
        
        except BalanceException as error :
            print(f" \n Transfer  incomplete : {error}")

    

class InterestRewardAccount(BankAccount):
    def deposit(self, amount):
        self.balance = self.balance + (amount *1.05)
        print("\n Deposit complete ")
        self.getBalance()



class savingsAcc(InterestRewardAccount):
    def __init__(self, initial_Amount , account_name):
        super().__init__(initial_Amount , account_name)
        self.fee = 5    

    def withdraw(self, amount):
        try:
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            print("\n Withdrawal complete ")
            self.getBalance()

        except BalanceException as error :
            print(f"\n Withdrawal interrupted \n\n : {error}")



  