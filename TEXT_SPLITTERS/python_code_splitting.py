from langchain_text_splitters import RecursiveCharacterTextSplitter ,Language


text = """class BankAccount:

    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.__balance = initial_balance  # Private attribute
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append(f"Deposit: +${amount:.2f} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and self.__balance >= amount:
            self.__balance -= amount
            self.transactions.append(f"Withdrawal: -${amount:.2f} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            print("Insufficient funds.")
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size = 300,
    chunk_overlap=0,
)

chunks = splitter.split_text(text)

print(chunks[0])
print(len(chunks))