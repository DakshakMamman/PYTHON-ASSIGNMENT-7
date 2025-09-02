"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

accounts = {}

def create_account(account_number, name, **kwargs):
    if account_number in accounts:
        print(f"Account {account_number} already exists.")
    else:
        accounts[account_number] = {
            "name": name,
            "balance": 0.0,
            **kwargs 
        }
        print(f"Account {account_number} created for {name}.")


def deposit(account_number, amount):
    if account_number not in accounts:
        return "Account not found!"
    accounts[account_number]["balance"] += amount
    name = accounts[account_number]["name"]
    return f"Deposited {amount} into {name}'s account."


def withdraw(account_number, amount):
    if account_number not in accounts:
        return "Account not found!"
    
    account = accounts[account_number]
    balance = account["balance"]
    overdraft = account.get("overdraft_limit", 0.0)

    if amount <= balance + overdraft:
        account["balance"] -= amount
        return f"Withdrew {amount} from {account['name']}'s account."
    else:
        return "Insufficient funds."

    

def transfer(from_acc, to_acc, amount):
    if from_acc not in accounts or to_acc not in accounts:
        return "One or both accounts not found."

    from_account = accounts[from_acc]
    to_account = accounts[to_acc]

    overdraft = from_account.get("overdraft_limit", 0.0)

    if amount <= from_account["balance"] + overdraft:
        from_account["balance"] -= amount
        to_account["balance"] += amount
        return f"Transferred {amount} from {from_account['name']} to {to_account['name']}."
    else:
        return "Insufficient funds to transfer."


create_account("ACC001", "Tom", overdraft_limit=100.0)
create_account("ACC002", "Mimi")

print(deposit("ACC001", 500))
print(withdraw("ACC001", 550))   
print(transfer("ACC001", "ACC002", 50))
