class Atm:
    def __init__ (self) :
        self.pin=""
        self.balance=0
        self.menu()

    def menu(self):
        user_input=input("""
                   Hello,how would you like to proceed?
                   1.Enter 1 to create pin
                   2.Enter 2 to withdraw
                   3.Enter 3 to deposit
                   4.Enter 4 to check balance
                   5.Enter 5 to exit

        """)
        if user_input=="1":
            self.create_pin()
        
        elif user_input=="2":
            self.withdraw()

        elif user_input=="3":
            self.deposit()

        elif user_input=="4":
            self.check_balance()

        else:
            print("bye")


    def create_pin(self):
        self.pin=input("enter your pin:")
        print("pin set successfully")

    def deposit(self):
        temp=input("enter your pin:")
        if temp==self.pin:
            amount=int(input("enter amount:"))
            self.balance=self.balance+amount
            print("deposit successful")
        else:
            print("wrong pin")

    def withdraw(self):
        temp=input("enter your pin:")
        if temp==self.pin:
            amount=int(input("enter amount:"))
            if amount<=self.balance:
                self.balance=self.balance-amount
                print("operation successful")
            
            else:
                print("insufficient balance")
        else:
            print("wrong pin")

    def check_balance(self):
        temp=input("enter your pin:")
        if temp==self.pin:
            print("your balance is:",self.balance)
        else:
            print("wrong pin")    