class BankAccount:

    def __init__(self):
        self.__accountnumber=0
        self.__balance=0

    def set_account(self,accountnumber):
        self.__accountnumber=accountnumber
    def get_account(self):
        return self.__accountnumber
    def set_balance(self,balance):
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def deposit(self,deposit):
        self.__balance+=deposit
    def withdraw(self,withdraw):
        if withdraw<=self.__balance:
            self.__balance-=withdraw
        else:
            return "Amount cannot be withdraw due to insufficient balance"

class Childsavings(BankAccount):

    def intrest(self):
        intrest=(self.get_balance())*0.5
        return intrest


def main():
    s=Childsavings()
    s.set_account(151848425184)
    s.set_balance(511584)
    s.deposit(5000)
    s.withdraw(2000)
    print("Bank account number:",s.get_account())
    print("Balance:",s.get_balance())
    print("Intrest:",s.intrest())

main()





