from pydantic import BaseModel, Field

class TravelInfo(BaseModel):
    countryFrom: str = Field(...)
    countryTo: str = Field(...)
    iscapital: bool = Field(...) # true - a capital of the given countryTo should exist in a response, false - shouldn't exist))
    isweather: bool = Field(...) # true - a string containing current values of temperature, humidity, condition, wind speed in the given countryTo should exist in a response, false - shouldn't exist))
    iscurrency: bool = Field(...) # true - a string containing current values of temperature, humidity, condition, wind speed in the given countryTo should exist in a response, false - shouldn't exist), required (true - reponse should have fields related to currencies such as currencyCodeFrom, currencyCodeTo, currencyNameFrom, currencyNameTo, exchangeRate))