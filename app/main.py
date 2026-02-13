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
        global global_df
        global_df = clean_data() # Load data into memory
        
        global agent_executor
        agent_executor = get_agent()
        print("Startup complete.")
    except Exception as e:
        print(f"Startup failed: {e}")



class Query(BaseModel):
    query: str

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # Use global_df if available, else empty info
    columns = global_df.columns.tolist() if 'global_df' in globals() else []
    
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "columns": columns,
        "filename": "In-Memory Data"
    })

@app.post("/ask")
async def ask(request: Query):
    inputs = {"messages": [{"role": "user", "content": request.query}]}
    res = agent_executor.invoke(inputs)
    return {"answer": res["messages"][-1].content}

@app.get("/get-data")
async def get_data():
    if 'global_df' not in globals():
         return {"error": "Data not loaded"}
    
    df_head = global_df.head(10)
    return df_head.where(pd.notnull(df_head), None).to_dict(orient="records")