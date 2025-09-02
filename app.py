# Object-Oriented Programming (OOPs) in Python - Bank Account Example

# -----------------------------------------------------------------------------
# 1. CLASS AND OBJECT
# The 'BankAccount' class is a blueprint for creating bank accounts.
# -----------------------------------------------------------------------------

class BankAccount:
    """
    This is the base class (parent class) for a generic bank account.
    It demonstrates the concepts of Class, Object, Encapsulation, and Abstraction.
    """

    # The __init__ method is a special method called a "constructor".
    # It's called when an object of this class is created.
    def __init__(self, account_number, account_holder_name, initial_balance=0.0):
        # --- ENCAPSULATION ---
        # These attributes are "private" by convention (prefixed with double underscore).
        # This means they should not be accessed directly from outside the class.
        # This protects the data from direct, uncontrolled modification.
        self.__account_number = account_number
        self.__account_holder_name = account_holder_name
        self.__balance = float(initial_balance)
        print(f"Account for {self.__account_holder_name} ({self.__account_number}) created.")

    # --- ABSTRACTION ---
    # These are public methods that provide a simple interface to interact with the object's data.
    # The user doesn't need to know *how* the balance is updated, just that they can deposit.

    def deposit(self, amount):
        """Deposits a given amount into the account."""
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount:.2f}. New balance is ${self.__balance:.2f}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraws a given amount from the account, if funds are sufficient."""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount:.2f}. New balance is ${self.__balance:.2f}.")
        else:
            print("Invalid withdraw amount or insufficient funds.")

    # This is a "getter" method. It provides read-only access to a private attribute.
    def get_balance(self):
        """Returns the current account balance."""
        return self.__balance

    def get_account_holder(self):
        """Returns the name of the account holder."""
        return self.__account_holder_name

    def display_details(self):
        """Displays the account details."""
        print("\n--- Account Details ---")
        print(f"Account Holder: {self.__account_holder_name}")
        print(f"Account Number: {self.__account_number}")
        print(f"Current Balance: ${self.__balance:.2f}")
        print("-----------------------")


# -----------------------------------------------------------------------------
# 4. INHERITANCE
# The 'SavingsAccount' and 'CheckingAccount' classes are child classes
# that inherit from the 'BankAccount' parent class.
# -----------------------------------------------------------------------------

class SavingsAccount(BankAccount):
    """
    A child class that inherits from BankAccount.
    It adds a specific attribute (interest_rate) and a new method.
    """
    def __init__(self, account_number, account_holder_name, initial_balance=0.0, interest_rate=0.02):
        # Call the constructor of the parent class (BankAccount)
        super().__init__(account_number, account_holder_name, initial_balance)
        self.__interest_rate = interest_rate

    def apply_interest(self):
        """Calculates and applies interest to the account."""
        interest_amount = self.get_balance() * self.__interest_rate
        print(f"Applying {self.__interest_rate*100}% interest...")
        self.deposit(interest_amount)


class CheckingAccount(BankAccount):
    """
    Another child class that inherits from BankAccount.
    It demonstrates Polymorphism by overriding the withdraw method.
    """
    def __init__(self, account_number, account_holder_name, initial_balance=0.0, overdraft_fee=35.0):
        super().__init__(account_number, account_holder_name, initial_balance)
        self.__overdraft_fee = overdraft_fee

    # --- 5. POLYMORPHISM ---
    # This 'withdraw' method OVERRIDES the parent's 'withdraw' method.
    # It has the same name but different behavior for this specific class.
    def withdraw(self, amount):
        """
        Allows withdrawal even if it results in a negative balance,
        but applies an overdraft fee.
        """
        if amount > 0:
            if self.get_balance() >= amount:
                # If funds are sufficient, call the original withdraw logic
                # from the parent class.
                super().withdraw(amount)
            else:
                # Overdraft scenario
                new_balance = self.get_balance() - amount - self.__overdraft_fee
                print(f"Insufficient funds. Withdrawing with an overdraft fee of ${self.__overdraft_fee:.2f}.")
                # Directly calling parent's deposit/withdraw methods to adjust balance
                super().withdraw(self.get_balance() - new_balance) # This is a bit of a trick to set the balance
        else:
            print("Withdrawal amount must be positive.")


# --- Main program execution ---
if __name__ == "__main__":
    print("--- Creating Objects ---")
    # Creating OBJECTS (instances) of our classes
    my_savings = SavingsAccount("SA1001", "John Doe", 1000, 0.05)
    my_checking = CheckingAccount("CA2001", "Jane Smith", 500)

    my_savings.display_details()
    my_checking.display_details()

    print("\n--- Interacting with Savings Account (John Doe) ---")
    my_savings.deposit(500)
    my_savings.withdraw(200)
    my_savings.apply_interest()
    my_savings.display_details()

    print("\n--- Interacting with Checking Account (Jane Smith) ---")
    my_checking.deposit(100)
    my_checking.withdraw(300)

    # --- Polymorphism in action ---
    # We call the same method 'withdraw', but it behaves differently.
    print("\n--- Demonstrating Polymorphism ---")
    print("Attempting to withdraw $700 from Checking Account (will cause overdraft)...")
    my_checking.withdraw(700) # This will use the CheckingAccount's overridden method
    my_checking.display_details()

    print("\n--- Direct access to encapsulated data (will cause an error) ---")
    try:
        # This line will fail because __balance is private (name-mangled by Python)
        print(my_savings.__balance)
    except AttributeError as e:
        print(f"Error: {e}")
        print("This demonstrates encapsulation. You must use get_balance() instead.")

    print(f"\nFinal balance for John (via getter): ${my_savings.get_balance():.2f}")
