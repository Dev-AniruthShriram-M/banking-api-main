from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

# ---------------------------
# In-memory storage
# ---------------------------

accounts = {}
transactions = {}
daily_transfers = {}

DAILY_LIMIT = 20000


# ---------------------------
# Request Models
# ---------------------------

class AccountCreate(BaseModel):
    name: str
    initial_balance: float


class DepositRequest(BaseModel):
    account_id: str
    amount: float


class WithdrawRequest(BaseModel):
    account_id: str
    amount: float


class TransferRequest(BaseModel):
    from_account: str
    to_account: str
    amount: float


# ---------------------------
# Fraud Detection
# ---------------------------

def check_fraud(amount):
    if amount > 10000:
        return True
    return False


# ---------------------------
# Daily Transfer Limit
# ---------------------------

def check_daily_limit(account_id, amount):

    if account_id not in daily_transfers:
        daily_transfers[account_id] = 0

    if daily_transfers[account_id] + amount > DAILY_LIMIT:
        return False

    daily_transfers[account_id] += amount
    return True


# ---------------------------
# Home Endpoint
# ---------------------------

@app.get("/")
def home():
    return {"message": "Banking API Running"}


# ---------------------------
# Create Account
# ---------------------------

@app.post("/create-account")
def create_account(account: AccountCreate):

    account_id = str(uuid.uuid4())

    accounts[account_id] = {
        "name": account.name,
        "balance": account.initial_balance
    }

    transactions[account_id] = []

    return {
        "account_id": account_id,
        "balance": account.initial_balance
    }


# ---------------------------
# Check Balance
# ---------------------------

@app.get("/balance/{account_id}")
def get_balance(account_id: str):

    if account_id not in accounts:
        return {"error": "Account not found"}

    return {
        "account_id": account_id,
        "balance": accounts[account_id]["balance"]
    }


# ---------------------------
# Deposit
# ---------------------------

@app.post("/deposit")
def deposit(data: DepositRequest):

    account_id = data.account_id
    amount = data.amount

    if account_id not in accounts:
        return {"error": "Account not found"}

    fraud = check_fraud(amount)

    accounts[account_id]["balance"] += amount

    transactions[account_id].append({
        "type": "deposit",
        "amount": amount,
        "suspicious": fraud
    })

    return {
        "message": "Deposit successful",
        "balance": accounts[account_id]["balance"],
        "suspicious": fraud
    }


# ---------------------------
# Withdraw
# ---------------------------

@app.post("/withdraw")
def withdraw(data: WithdrawRequest):

    account_id = data.account_id
    amount = data.amount

    if account_id not in accounts:
        return {"error": "Account not found"}

    if accounts[account_id]["balance"] < amount:
        return {"error": "Insufficient funds"}

    fraud = check_fraud(amount)

    accounts[account_id]["balance"] -= amount

    transactions[account_id].append({
        "type": "withdraw",
        "amount": amount,
        "suspicious": fraud
    })

    return {
        "message": "Withdrawal successful",
        "balance": accounts[account_id]["balance"],
        "suspicious": fraud
    }


# ---------------------------
# Transfer
# ---------------------------

@app.post("/transfer")
def transfer(data: TransferRequest):

    from_account = data.from_account
    to_account = data.to_account
    amount = data.amount

    if from_account not in accounts:
        return {"error": "Sender account not found"}

    if to_account not in accounts:
        return {"error": "Receiver account not found"}

    if accounts[from_account]["balance"] < amount:
        return {"error": "Insufficient balance"}

    if not check_daily_limit(from_account, amount):
        return {"error": "Daily transfer limit exceeded"}

    fraud = check_fraud(amount)

    accounts[from_account]["balance"] -= amount
    accounts[to_account]["balance"] += amount

    transactions[from_account].append({
        "type": "transfer_sent",
        "amount": amount,
        "to": to_account,
        "suspicious": fraud
    })

    transactions[to_account].append({
        "type": "transfer_received",
        "amount": amount,
        "from": from_account,
        "suspicious": fraud
    })

    return {
        "message": "Transfer successful",
        "suspicious": fraud
    }


# ---------------------------
# Transaction History
# ---------------------------

@app.get("/transactions/{account_id}")
def get_transactions(account_id: str):

    if account_id not in transactions:
        return {"error": "Account not found"}

    return {
        "account_id": account_id,
        "transactions": transactions[account_id]
    }
