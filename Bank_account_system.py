class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    
    def deposit(self,amount):
        self.__balance += amount

    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient Balance")

    "Since self_balance is private we can't access directly from outside,so created method to OPEN it "
    def get_balance(self):     
        return self.__balance
    
    def get_details(self):
        return self.name,self.__balance
    
acc = BankAccount("Ganesh",1000)
acc.deposit(500)
acc.withdraw(200)

name, balance = acc.get_details()
print(f"Remaining balance in {name} is {balance}")
