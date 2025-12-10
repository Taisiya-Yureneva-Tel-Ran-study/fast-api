from pydantic import BaseModel

class TravelInfoResponse(BaseModel):
    countryFrom: str
    countryTo: str
    capitalTo: str | None = None # should exist only if iscapital in request is True, validation of it should be done in a middleware functionality))
    weatherTo: str | None = None # (should exist only if isweather in request is True, validation of it should be done in a middleware functionality))
    currencyCodeFrom: str | None = None # (string with length 3 symbols, optional (should exist only if iscurrency in request is True, validation of it should be done in a middleware functionality) )
    currencyCodeTo: str | None = None # (string with length 3 symbols, optional (should exist only if iscurrency in request is True, validation of it should be done in a middleware functionality) )
    currencyNameFrom: str | None = None # (string , optional (should exist only if iscurrency in request is True, validation of it should be done in a middleware functionality) )
    currencyNameTo: str | None = None # (string , optional (should exist only if iscurrency in request is True, validation of it should be done in a middleware functionality) )
    exchangeRate: float | None = None # (float , optional (should exist only if iscurrency in request is True, validation of it should be done in a middleware functionality) )