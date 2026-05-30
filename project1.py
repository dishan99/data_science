class BankAccount:

    
    def __init__(self, name, age, phone, email, address,
                 account_number, account_type,
                 bank_name, branch_name, ifsc_code,
                 balance):

        
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email
        self.address = address

       
        self.bank_name = bank_name
        self.branch_name = branch_name
        self.ifsc_code = ifsc_code
        self.account_number = account_number
        self.account_type = account_type

        
        self.__balance = balance

    
    def deposit(self, amount):

        self.__balance += amount

        print(f"Rs.{amount} deposited successfully")

    
    def withdraw(self, amount):

        if amount <= self.__balance:

            self.__balance -= amount

            print(f"Rs.{amount} withdrawn successfully")

        else:
            print("Insufficient Balance")

    
    def check_balance(self):

        print("Current Balance : Rs.", self.__balance)

    
    def display(self):

        print("\n========== CUSTOMER DETAILS ==========")

        print("Customer Name   :", self.name)
        print("Age             :", self.age)
        print("Phone Number    :", self.phone)
        print("Email           :", self.email)
        print("Address         :", self.address)

        print("\n========== BANK DETAILS ==========")

        print("Bank Name       :", self.bank_name)
        print("Branch Name     :", self.branch_name)
        print("IFSC Code       :", self.ifsc_code)
        print("Account Number  :", self.account_number)
        print("Account Type    :", self.account_type)

        print("\n========== ACCOUNT STATUS ==========")

        print("Available Balance : Rs.", self.__balance)



class SavingsAccount(BankAccount):

    
    def withdraw(self, amount):

        if amount > 5000:
            print("Cannot withdraw more than Rs.5000 at once")

        else:
            super().withdraw(amount)



acc1 = SavingsAccount(
    "Lynx",
    20,
    "9812345678",
    "lynx@gmail.com",
    "Kathmandu, Nepal",
    123456789,
    "Savings",
    "Nepal Bank Limited",
    "Kathmandu Branch",
    "NBL001KT",
    20000
)


while True:

    print("\n========== BANK MANAGEMENT SYSTEM ==========")

    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Display Full Details")
    print("5. Exit")

    choice = int(input("\nEnter your choice : "))

    match choice:

        case 1:

            amount = int(input("Enter deposit amount : "))
            acc1.deposit(amount)

        case 2:

            amount = int(input("Enter withdrawal amount : "))
            acc1.withdraw(amount)

        case 3:

            acc1.check_balance()

        case 4:

            acc1.display()

        case 5:

            print("Thank You for Using Banking System")
            break

        case _:

            print("Invalid Choice")