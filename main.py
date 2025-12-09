from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic_core import ValidationError

from models.item import Item
from models.item_res import ItemRes

ITEM_DB: list[ItemRes] = []
app = FastAPI()

@app.exception_handler(RequestValidationError)
async def request_validation_handler(req: Request, e: RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={
            "details": e.errors() 
        }
    )

@app.exception_handler(ValidationError)
async def validation_handler(req: Request, e: ValidationError):
    return JSONResponse(
        status_code=500,
        content = {
            "details": e.errors()
        }
    )
@app.get("/health")
async def health():
    return {"status": "running"}

@app.post("/items")
async def createItem(item: Item):
    itemRes: ItemRes = ItemRes(
        productName=item.productName,
        price=item.price,
        quantity=item.quantity,
        owner="user"
    )
    ITEM_DB.append(itemRes)
    return itemRes

@app.get("/items")
async def getItems():
    return ITEM_DB

@app.get("/items/{item_name}")
async def getItem(item_name: str):
    return {"item_name": item_name}