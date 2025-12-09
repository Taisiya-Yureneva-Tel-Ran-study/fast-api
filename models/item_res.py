from pydantic import BaseModel

class ItemRes(BaseModel):
    productName: str
    price: int
    quantity: int
    owner: str