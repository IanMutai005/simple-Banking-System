from  bankaccount import *

Ian = BankAccount(10000,"Mutai")
Kongeso = BankAccount(12000, "Kongeso")


Kongeso.deposit(500)

Monda = InterestRewardAccount(35000 , " Mkisii Account ")
Monda.deposit (600)


Katile = savingsAcc(70000 , "Future Trips")
Katile.deposit(70000)
Katile.withdraw(143500)
Katile.transferFunds(1500 , Ian )