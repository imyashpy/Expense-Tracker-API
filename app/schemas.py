from pydantic import BaseModel
from datetime import date
from typing import Optional

class Expense(BaseModel):
    exp_id:int
    user_id:int
    description:str
    amount:float
    category:str
    date:date



#diff model for partial updates
class ExpenseUpdate(BaseModel):
    description: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    date: Optional[str] = None
