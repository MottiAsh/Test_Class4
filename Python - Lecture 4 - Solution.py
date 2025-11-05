# %%
class BankAccount:
    defaultAccNumber = 1  # Class attribute

    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance  # Public attribute
        self.accountNumber = BankAccount.defaultAccNumber
        BankAccount.defaultAccNumber += 1

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance!")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.balance -= amount

    def get_balance(self):
        return self.balance

    # __str__ method to provide a string representation of the object when printed
    # This method is called when we use print() on an instance of this class
    def __str__(self):
        return f"Account({self.accountNumber}, {self.name}, Balance: {self.balance})"

if __name__ == '__main__':
    a1 = BankAccount("Alice", 500)
    a2 = BankAccount("Bob", 1000)

    a1.deposit(200)
    a2.withdraw(1500)

    print(a1)
    print(a2)

# %%
# Desired Standard Format: +972-XX-XXXXXXX, such as +972-54-1234567
import re

# List of various phone formats
phones = [
    "054-1234567",
    "054 1234567",
    "054-123-4567",
    "08-1234567",
    "08 - 1234567",
    "+972-541234567",
    "+972541234567",
    "00972541234567",
    "+972-54-1234567"
]

def normalize_phone(phone):
    # Step 1: Remove spaces and dashes
    clean = re.sub(r'[\s\-]', '', phone)

    # Step 2: Normalize to start with +972
    if clean.startswith('00972'):
        clean = '+972' + clean[5:]
    elif clean.startswith('0'):
        clean = '+972' + clean[1:]
    elif clean.startswith('+972'):
        pass  # already OK
    else:
        return '❌ Invalid Format'

    # Step 3: Match and format as +972-XX-XXXXXXX
    match = re.match(r'^\+972(\d{1,2})(\d{7})$', clean)
    if match:
        return f'+972-{match.group(1)}-{match.group(2)}'
    else:
        return '❌ Invalid Format'

# Test and print results
for phone in phones:
    print(f"{phone} → {normalize_phone(phone)}")
# %%
