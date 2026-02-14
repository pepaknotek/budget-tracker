from fastapi import FastAPI
from database import create_db_and_tables, add_transaction, get_transactions, Transaction

app = FastAPI()

# Create database tables on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Root
@app.get("/")
def read_root():
    return {"message": "Hello, Budget Tracker!"}

# Add a transaction
@app.post("/transactions")
def create_transaction(tx: Transaction):
    added_tx = add_transaction(tx)
    return {"status": "added", "transaction": added_tx}

# List all transactions
@app.get("/transactions")
def list_transactions():
    return get_transactions()
