"""FastAPI entry point for the Bookstore app.

Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI  # app class
from db import create_table  # table-creation helper
from routes import router as books_router  # the /books endpoints
import models  # noqa: F401  # registers Book on Base so create_table() knows which tables to create

create_table()  # runs once at app startup; creates missing tables, leaves existing ones untouched

app = FastAPI()  # the application object uvicorn serves
app.include_router(books_router)  # connect the /books endpoints to the app

