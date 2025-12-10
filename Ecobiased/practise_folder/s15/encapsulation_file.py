class BankAccount:

    def __init__(self, account_number, balance):
        self.account_number = account_number # public attribute
        self.__balance = balance # private attribute

    # public method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance is {self.__balance}")
        else:
            print("Invalid deposit amount")

    # public method to withdraw money
    def withdraw(self, amount):
        if 0 < amount < self.__balance:
            self.__balance -= amount
            print(f"Withdrawn {amount}. Remaining balance is {self.__balance}")
        else:
            print("Insufficient balance or invalid amount.")

    # Get method to access private balance safely
    def get_balance(self):
        return self.__balance


# create an object
account = BankAccount('12345', 5000)

# Accessing public data
print("Account Number: ", account.account_number)

# Accessing private data directly Not Allowed
# print(account.__balance) # Attribute error

# Accessing via public method correct way
print("current balance is ", account.get_balance())

# performing operations
account.deposit(1000)
account.withdraw(2000)

# direct modification of private variable wrong way
account.__balance = 10000
print("After trying to modify private balance directly:", account.get_balance())