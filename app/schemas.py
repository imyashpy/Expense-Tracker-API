from pydantic import BaseModel

class Expense(BaseModel):
    id: int
    expenses: dict[str, int]


class UpdateExpense(BaseModel):
    expenses: dict[str, int]