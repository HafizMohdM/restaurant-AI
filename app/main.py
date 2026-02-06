from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from .data_cleaning import clean_data
from .llm_router import get_agent
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.on_event("startup")
async def startup():
    try:
        clean_data() # Ensure data is ready
        global agent_executor
        agent_executor = get_agent()
        print("Startup complete.")
    except Exception as e:
        print(f"Startup failed: {e}")



class Query(BaseModel):
    query: str

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    df = pd.read_csv("data/cleaned_restaurant_sales.csv", nrows=0)
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "columns": df.columns.tolist(),
        "filename": "cleaned_restaurant_sales.csv"
    })

@app.post("/ask")
async def ask(request: Query):
    inputs = {"messages": [{"role": "user", "content": request.query}]}
    res = agent_executor.invoke(inputs)
    return {"answer": res["messages"][-1].content}

@app.get("/get-data")
async def get_data():
    df = pd.read_csv("data/cleaned_restaurant_sales.csv").head(10)
    return df.where(pd.notnull(df), None).to_dict(orient="records")