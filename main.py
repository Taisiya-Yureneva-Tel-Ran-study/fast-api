from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic_core import ValidationError
from requests import Response

from models.item import Item
from models.item_res import ItemRes
from logger import logger
from models.travel_info import TravelInfo
from models.travel_info_res import TravelInfoResponse

ITEM_DB: list[ItemRes] = []
app = FastAPI()

@app.middleware("http")
async def log_request(req: Request, callNext):
    logger.info("method: %s, url: %s", req.method, req.url.path)
    resp: Response = await callNext(req)
    logger.info("status code: %s", resp.status_code)
    return resp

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
    logger.debug("Health endpoint called")
    return {"status": "running"}

@app.post("/items")
async def createItem(item: Item):
    logger.debug("Creating item: %s, price: %s", item.productName, item.price)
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

@app.post("/travel/info")
async def travelInfo(request: TravelInfo):
    logger.debug("Travel info request from %s to %s", request.countryFrom, request.countryTo)
    response: TravelInfoResponse = TravelInfoResponse(
        countryFrom=request.countryFrom,
        countryTo=request.countryTo,
    )
    return response