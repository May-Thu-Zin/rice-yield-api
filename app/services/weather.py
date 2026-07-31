import pandas as pd
from app.services.gee_weather import get_rainfall, get_temperature

# Load village Excel
villages = pd.read_excel("data/Villages.xlsx")
villages.columns = villages.columns.str.strip()

def get_Weather(data: dict):

    township = data["township"]
    village = data["village"]
    current_month=data["month"]
    current_year=data["year"]

    print(township, village)

    villages["Township"] = (
    villages["Township"]
    .astype(str)
    .str.strip()
    )

    villages["Village"] = (
    villages["Village"]
    .astype(str)
    .str.strip()
    )

    township = township.strip()
    village = village.strip()

    # Find village coordinate
    result = villages[
        (villages["Township"] == township) &
        (villages["Village"] == village)
    ]

    if result.empty:
        return {
            "error": "Village not found"
        }

    latitude = float(result.iloc[0]["Latitude"])
    longitude = float(result.iloc[0]["Longitude"])
    
    

    month_names = {
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November"
    }

    sample_rainfall = {
    "May": 120,
    "June": 250,
    "July": 300,
    "August": 280,
    "September": 220,
    "October": 150,
    "November": 80
    }

    sample_temperature = {
    "May": 30.5,
    "June": 31.0,
    "July": 31.2,
    "August": 30.8,
    "September": 30.2,
    "October": 29.5,
    "November": 28.5
    }


    current_month = data["month"]

    rainfall = {}
    temperature = {}
   

    for m in range(5, current_month + 1):

        month = month_names[m]

        rainfall[month] = get_rainfall(latitude, longitude, current_year , m)
        temperature[month] = get_temperature(latitude, longitude,village, current_year , m)

   
    return {
    "township": township,
    "village": village,
    "latitude": latitude,
    "longitude": longitude,
    "rainfall": rainfall,
    "temperature": temperature
}
