from fastapi import FastAPI
from monday_client import get_board_items
from data_processing import normalize_data
from agent import answer_query

app = FastAPI()

# Replace these with your real board IDs
DEALS_BOARD = 5027110931
WORK_BOARD = 5027110914


@app.get("/")
def home():
    return {"message": "Monday AI Agent is running"}


@app.get("/query")
def query_agent(question: str):

    # Fetch board data from Monday
    deals_data = get_board_items(DEALS_BOARD)
    work_data = get_board_items(WORK_BOARD)

    # Extract items safely
    deals_items = deals_data.get("data", {}).get("boards", [{}])[0].get("items_page", {}).get("items", [])
    work_items = work_data.get("data", {}).get("boards", [{}])[0].get("items_page", {}).get("items", [])

    # Normalize into pandas DataFrames
    deals_df = normalize_data(deals_items)
    work_df = normalize_data(work_items)

    # Send data + question to AI agent
    result = answer_query(question, deals_df, work_df)

    return {
        "question": question,
        "response": result
    }