from pydantic import BaseModel

"""class RiceInput(BaseModel):
    village:str
    soil_type:str
    variety_type:str
    harvest_acres:float
    may_rainfall:float
    june_rainfall:float
    july_rainfall:float
    august_rainfall:float
    september_rainfall:float
    october_rainfall:float
    november_rainfall:float
    may_temperature:float
    june_temperature:float
    july_temperature:float
    august_temperature:float
    september_temperature:float
    october_temperature:float
    november_temperature:float
"""
class PredictionInput(BaseModel):
    township:str
    village:str
    soil_type:str
    variety_type:str
    month:int
    rainfall:dict[str,float]
    temperature:dict[str,float]
    