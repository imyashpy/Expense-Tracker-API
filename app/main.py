from fastapi import FastAPI, HTTPException
from models import Expense,ExpenseUpdate

app = FastAPI()

@app.get("/")
async def root():
    return {"response":"server is running"}

expenses = [
    {
        "exp_id": 1,
        "user_id": 1,
        "description": "pen",
        "amount": 20,
        "category": "stationery",
        "date": "2026-02-12"
    },
    {
        "exp_id": 2,
        "user_id": 1,
        "description": "mobile",
        "amount": 15000,
        "category": "electronics",
        "date": "2026-02-13"
    }
]

#getting all expenses!
@app.get("/expenses")
async def get_all_expenses():
    return expenses


#filter expenses
@app.get("/expenses/{exp_id}")
async def get_one_expense(exp_id: int):
    for exp in expenses:
        if exp ["exp_id"] == exp_id:
            return exp

    raise HTTPException(status_code=404, detail="Expense not found")


#creating an expense (now comes the post route cuz we are sending some data to the server to create)
#we have to test it on Swagger or Postman
@app.post("/create_expenses")
async def create_expense(expense:Expense):
    return {"response":"expense created successfully",
            "expense":expense}




#partial updates
@app.patch("/expenses/{exp_id}")
async def patch_expense(exp_id: int, updated_data: ExpenseUpdate):
    for exp in expenses:
        if exp["exp_id"] == exp_id:

            data = updated_data.dict(exclude_unset=True)
            exp.update(data)

            return {
                "message": "Expense updated",
                "expense": exp
            }

    raise HTTPException(status_code=404, detail="Expense not found")




#full update
@app.put("/expenses/{exp_id}")
async def put_expense(exp_id: int, new_data: Expense):
    for index, exp in enumerate(expenses):
        if exp["exp_id"] == exp_id:

            expenses[index] = new_data.dict()

            return {
                "message": "Expense fully updated",
                "expense": expenses[index]
            }

    raise HTTPException(status_code=404, detail="Expense not found")



#deleting the expense!
@app.delete("/expenses/{exp_id}")
async def delete_expense(exp_id: int):
    #we cant just use simple for loop cuz that will be just a reference
    #if we reassign axp! that will make no impact
    #thats why enumerate
    for index, exp in enumerate(expenses):
        if exp["exp_id"] == exp_id:

            deleted_expense = expenses.pop(index)

            return {
                "message": "Expense deleted successfully",
                "deleted_expense": deleted_expense
            }

    raise HTTPException(status_code=404, detail="Expense not found")
