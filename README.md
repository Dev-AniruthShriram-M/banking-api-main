# Mini Banking Transaction API

A simple banking backend API built using Python and FastAPI.
This project simulates basic banking operations such as account creation, deposits, withdrawals, transfers, and fraud detection.

## Features

* Create bank accounts
* Deposit money
* Withdraw money
* Transfer money between accounts
* Transaction history tracking
* Basic fraud detection for large transactions

## Tech Stack

* Python
* FastAPI
* REST APIs
* GitHub

## Project Structure

```
banking-api
│
├── main.py
├── requirements.txt
└── README.md
```

## Run Locally

Install dependencies:

```
pip install -r requirements.txt
```

Start the API server:

```
uvicorn main:app --reload
```

Open the API docs:

```
http://127.0.0.1:8000/docs
```

## Example API Endpoints

Create Account

```
POST /create-account
```

Deposit

```
POST /deposit
```

Withdraw

```
POST /withdraw
```

Transfer

```
POST /transfer
```

Transaction History

```
GET /transactions/{account_id}
```

## Future Improvements

* Persistent database (PostgreSQL / DynamoDB)
* Authentication for users
* Transaction limits
* Frontend banking dashboard

Live API:
https://bk1nl0ev93.execute-api.us-east-1.amazonaws.com/default/banking-api
