import ee
from datetime import datetime
import os
import json
from google.oauth2 import service_account

import os

credentials_json = os.getenv("EARTH_ENGINE_CREDENTIALS")

print(
    "EARTH ENGINE VARIABLE EXISTS:",
    credentials_json is not None
)

if not credentials_json:
    raise RuntimeError(
        "EARTH_ENGINE_CREDENTIALS is not set in Railway Variables"
    )

try:
    service_account_info = json.loads(credentials_json)

    credentials = service_account.Credentials.from_service_account_info(
        service_account_info,
        scopes=[
            "https://www.googleapis.com/auth/cloud-platform"
        ]
    )

    ee.Initialize(
        credentials,
        project="maythu-123"
    )

    print("Earth Engine initialized successfully.")

except json.JSONDecodeError as e:
    raise RuntimeError(
        "EARTH_ENGINE_CREDENTIALS contains invalid JSON"
    ) from e

except Exception as e:
    raise RuntimeError(
        f"Earth Engine initialization failed: {e}"
    ) from e

def get_rainfall(latitude, longitude, year, month):

    point = ee.Geometry.Point(
        [longitude, latitude]
    )

    start = ee.Date.fromYMD(
        year,
        month,
        1
    )
    today = datetime.now()
    if year == today.year and month == today.month:

        end = ee.Date(
            today.strftime("%Y-%m-%d")
        )

    else:

        # Previous months: use full month
        end = start.advance(
            1,
            "month"
        )
    
    

    chirps = ee.ImageCollection('UCSB-CHG/CHIRPS/DAILY')\
        .filterDate(start, end)
    chirps_sum = chirps.select('precipitation').sum()
    print("Start:", start.format().getInfo())
    print("End:", end.format().getInfo())

    print(
    "Images:",
    chirps.size().getInfo()
    )
    rainfall = chirps_sum.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point,
        scale=5000
    ).getInfo()
    

    if "precipitation" in rainfall:
      return round(rainfall["precipitation"], 2)

    return 0.0

def get_temperature(latitude, longitude,village, year, month):

    villages_fc = ee.FeatureCollection([
    ee.Feature(
        ee.Geometry.Point([latitude, longitude]),
        {"Village": village}
    )
])

    point = ee.Geometry.Point(
        [longitude, latitude]
    )

    start = ee.Date.fromYMD(
        year,
        month,
        1
    )

    end = start.advance(
        1,
        "month"
    )
    collection = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR') \
                        .filterDate(start, end)

        # Monthly mean temperature (Kelvin → Celsius)
    temp_img = collection.select('temperature_2m').mean() \
                             .subtract(273.15)

        # ----------------------------
        # Village-level extraction
        # ----------------------------
    result = temp_img.reduceRegion(
    reducer=ee.Reducer.mean(),
    geometry=point,
    scale=10000
).getInfo()

    return  round(result["temperature_2m"], 2)

  
