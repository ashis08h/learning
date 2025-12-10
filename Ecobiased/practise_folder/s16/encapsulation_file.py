class BankAccount:

    def __init__(self, account_number, balance):
        self.account_number = account_number # public attribute
        self.__balance = balance # private attribute

    # public method to deposit amount
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New Balance is {self.__balance}")
        else:
            print(f"Invalid amount.")

    # public method to withdraw money
    def withdraw(self, amount):
        if 0 < amount < self.__balance:
            self.__balance -= amount
            print(f"Withdrawn {amount}. Remaining amount is {self.__balance}")
        else:
            print("Insufficient balance or invalid amount")

    # Get method to access private variable safely.
    def get_balance(self):
        return self.__balance


# create an object
ba = BankAccount('12345', 5000)

# accessing public data
print(ba.account_number)

# accessing private data directly not allowed
# print(ba.__balance)

# accessing via public method correct way
print(ba.get_balance())

# performing operations
ba.deposit(1000)
ba.withdraw(2000)

# direct modification of private variable wrong way
ba.__balance = 1000
print("After trying modify private variable", ba.get_balance())

