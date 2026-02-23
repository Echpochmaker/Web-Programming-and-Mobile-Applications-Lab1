from fastapi import FastAPI
from datetime import date

app = FastAPI()

def days_until_new_year():
    today = date.today()
    next_new_year = date(today.year + 1, 1, 1)
    return (next_new_year - today).days

@app.get("/info")
async def get_info():
    return {"days_before_new_year": days_until_new_year()}