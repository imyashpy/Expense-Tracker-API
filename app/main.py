#necessary imports
from fastapi import FastAPI, HTTPException
from app.schemas import Expense, UpdateExpense

#making an object
app = FastAPI()

#using LIST in-memory datatype
expenses = [
    {"id":1, "expenses": {"radio":200, "laptop":400}},
    {"id":2, "expenses":{"dairy":200, "cream":400}}
]

#root route (HOME)
@app.get("/")
async def root():
    return {"response": "server is running!"}


#getting all expenses
@app.get("/expenses")
def get_expenses():
    return expenses


#getting expenses by id (showing required expenses)
#using path parameter!
@app.get("/my_expenses/{id}")
def show_expense(id: int):
    for expense in expenses:
        if expense["id"] == id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


#using pydantic model to add data (post route)
#using .dict() to convert json into dictionary
#if not .dict(), use model_dump
@app.post("/add_expense")
def add_expense(expense: Expense):
    expenses.append(expense.dict())
    return {
        "message": "Expense added successfully",
        "data": expense
    }


#updating expenses! (not requiring id here!)
#showing put route
@app.put("/expenses/{id}")
def update_expense(id: int, u_expense: UpdateExpense):
    for index, expense in enumerate(expenses):
        if expense["id"] == id:
            expenses[index] = u_expense.dict()
            expenses[index]["id"] = id
            return {
                "message": "Expense updated successfully",
                "data": expenses[index]
            }

    raise HTTPException(status_code=404, detail="Expense not found")


#deleting expense!
#showing delete route!
@app.delete("/expenses/{id}")
def delete_expense(id: int):
    for i, expense in enumerate(expenses):
        if expense["id"] == id:
            deleted = expenses.pop(i)
            return {"message": "Expense deleted successfully", "data": deleted}

    raise HTTPException(status_code=404, detail="Expense not found")
