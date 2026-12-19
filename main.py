"""FastAPI entry point for the Bookstore app.

Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI# app class, dependency injection and HTTP errors
from db import create_table  # DB session dependency and the table-creation helper
import models  # noqa: F401  # registers Book on Base so create_table() knows which tables to create

create_table()  # runs once at app startup; creates missing tables, leaves existing ones untouched

app = FastAPI()  # the application object uvicorn serves

