from abc import ABC, abstractmethod

import sql

class Account(ABC):           # Abstract Base Class

    def __init__(self, owner, account_no, balance):    # initializar constructor
        self.owner = owner
        self.account_no = account_no
        self.balance = balance

    def deposit(self, amount):           # for depositing money
        self.balance += amount
        return f"Your current balance is Rs. {self.balance}."

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def monthly_process(self):
        pass

class SavingAccount(Account):

    def __init__(self, owner, account_no, balance, interest_rate):
        super().__init__(owner, account_no, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        if amount > self.balance:
            return(f"You entered insufficient balance!")
        self.balance -= amount
    
    def monthly_process(self):              # adding interest on accounts
        interest = (self.balance * self.interest_rate) / 12
        self.balance += interest

class CurrentAccount(Account):

    def __init__(self, owner, account_no, balance, loan_limit, fees):
        super().__init__(owner, account_no, balance)
        self.loan_limit = loan_limit
        self.fees = fees

    def withdraw(self, amount):
        if self.balance < amount:
            return(f"You entered insufficient balance!")
        if self.balance - amount <= -self.loan_limit:
            return("Your loan limit has exceeded!")
        self.balance -= amount

    def monthly_process(self):
        if self.balance < 0:
            self.balance -= self.fees

class Bank:

    def __init__(self, name):
        self.name = name
        self.accounts = {}

    def add(self, account: Account):               # adding accounts into Account object
        self.accounts[account.account_no] = account

    def get(self, account_no):                     # returning account_no from accounts
        return self.accounts[account_no]
    
    def transfer(self, account_no_from, account_no_to, amount):
        sender = self.get(account_no_from)
        receiver = self.get(account_no_to)

        sender.withdraw(amount)
        receiver.deposit(amount)

    def save_to_db(self):
        acc_type = str(input("Enter account's type: "))
        if acc_type == "Saving":
            acc_owner = str(input("Enter owner's name: "))
            acc_no = int(input("Enter account no: "))
            acc_balance = int(input("Enter account balance: "))
            rate = int(input("Enter interest rate: "))

            insert_query = "INSERT INTO accounts (acc_type, acc_owner, acc_no, acc_balance, rate) VALUES (%s, %s, %s, %s, %s)"
            sql.cur.execute(insert_query, (acc_type, acc_owner, acc_no, acc_balance, rate))
        else: 
            acc_owner = str(input("Enter owner's name: "))
            acc_no = int(input("Enter account no: "))
            acc_balance = int(input("Enter account balance: "))
            credit_limit = int(input("Enter Loan Limit: "))
            loan = int(input("Enter fee: "))

            insert_query = "INSERT INTO accounts (acc_type, acc_owner, acc_no, acc_balance, credit_limit, loan) VALUES (%s, %s, %s, %s, %s, %s)"
            sql.cur.execute(insert_query, (acc_type, acc_owner, acc_no, acc_balance, credit_limit, loan))

            sql.conn.commit()
            print("✅ Data saved successfully!")

    def show_acc(self):

       sql.cur.execute("SELECT * FROM accounts")
       rows = sql.cur.fetchall()

       for row in rows:
           print(row)

    def show(self):

        sql.cur.execute("SELECT acc_no FROM accounts")
        rows = sql.cur.fetchall()

        for row in rows:
           print(row)

    def options(self):

        print("Enter 1 to add an account. \nEnter 2 to Load account no. "
        "\nEnter 3 to show all accounts. \nEnter 4 to exit. ")

        n = int(input("Enter your choice: "))

        if n == 1:
            bank.save_to_db()

        elif n == 2:
            bank.show()
        elif n == 3:
            bank.show_acc()
        elif n == 4:
            sql.cur.close()
            sql.conn.close()
            print("PostgreSQL connection closed.")
        else:
            print("Invalid Choice!")

bank = Bank("Standard Charted Bank")
acc1 = SavingAccount("Sadia", "S-432", 500, 50)
acc2 = CurrentAccount("Shabir", "F-322", 1000, 500, 10)
bank.add(acc1)
bank.add(acc2)
acc1.deposit(1500)
bank.get("S-432").deposit(500)
bank.transfer("S-432", "F-322", 1000)
bank.options()