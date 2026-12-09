class ATM:
    def __init__(self,balance,pin):
        self.balance = balance
        self.pin = pin

    def check_pin(self):
        user_pin = int(input("Enter the pin :"))

        if user_pin == self.pin:
            print("Valid pin") 
            return True

        else:
            print("Invalid pin")
            return False

    def check_balance(self):
        if self.check_pin():
            print("Your balance is :",self.balance)

    def deposite(self):
        if self.check_pin():
           self.balance = self.balance + self.amount
           print("deposite succesfully")

    def withraw(self,amount):
        if self.check_pin():
            if amount > self.balance:
                print("Insufficient balance")

            else:
                self.balance = self.balance - self.amount
                print(self.balance,"withraw succesfully")

    def change_pin(self):
        newpin = int(input("Enter the new pin :"))
        self.newpin = newpin

    def menu(self):

        while(True):
            print("\n1 : check pin")
            print("\n2 : check balance")
            print("\n3 : Deposite")
            print("\n4 : withraw")
            print("\n5 : change pin")
            print("\n6 : Exit")

            choice = int(input("Enter the choice : "))
            if choice == 1:
                self.check_pin()
            elif choice == 2:
                self.check_balance()
            elif choice == 3:
                amt = int(input("Enter the Amount : "))
                self.deposite(amt)
            elif choice == 4:
                amt = int(input("Enter the Amount :"))
                self.withraw(amt)
            elif choice == 5:
                self.change_pin()
            else:
                exit()


s1 = ATM(20000,1234)
s1.menu()