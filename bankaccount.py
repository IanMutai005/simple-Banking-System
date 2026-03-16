class BalanceException:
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
        print(f"\n Account '{self.name}'  has a balance of ${self.balance :.2f} \n\n Deposit complete ")

    def viableTransaction(self, amount):
        if self.balance >= amount :
            return
        else:
            raise BalanceException(f"\n Transaction interrupted \n  Sorry , Account '{self.name} only has $ {self.balance} in the account ")
    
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
            print("\n Transfer complete ✅✅✅\\n ******************\n\n")
        
        except BalanceException as error :
            print(f" \n Transfer  incomplete : {error}")

  