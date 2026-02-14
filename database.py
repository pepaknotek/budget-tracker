from sqlmodel import SQLModel, Field, create_engine, Session, select
from datetime import date
from typing import List

# Define the Transaction table
class Transaction(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    type: str       # "income" or "expense"
    category: str
    amount: float
    date: date
    note: str | None = None

# SQLite database URL
sqlite_file_name = "budget.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)

# Create the tables
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

# CRUD helper functions
def add_transaction(tx: Transaction):
    with Session(engine) as session:
        session.add(tx)
        session.commit()
        session.refresh(tx)
        return tx

def get_transactions() -> List[Transaction]:
    with Session(engine) as session:
        statement = select(Transaction)
        results = session.exec(statement)
        return results.all()
