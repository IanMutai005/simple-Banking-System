from  bankaccount import *

Ian = BankAccount(10000,"Mutai")
Kongeso = BankAccount(12000, "Kongeso")



Ian.withdraw(300)
Ian.transferFunds(1200, Kongeso)
