from app.schemas.rice import PredictionInput
from app.services.model import (May,June,July,August,September,October,November)
import pandas as pd
"""def predict_yield(data: PredictionInput):

    input_df = pd.DataFrame([{
        "village": data.village,
        "soil_type": data.soil_type,
        "variety_type": data.variety_type,
        "harvest_acres": data.harvest_acres,
        "May_Rainfall": data.may_rainfall,
        "June_Rainfall": data.june_rainfall,
        "July_Rainfall": data.july_rainfall,
        "Aug_Rainfall": data.august_rainfall,
        "Sept_Rainfall": data.september_rainfall,
        "Oct_Rainfall": data.october_rainfall,
        "Nov_Rainfall": data.november_rainfall,
        "temp_may": data.may_temperature,
        "temp_jun": data.june_temperature,
        "temp_jul": data.july_temperature,
        "temp_aug": data.august_temperature,
        "temp_sep": data.september_temperature,
        "temp_oct": data.october_temperature,
        "temp_nov": data.november_temperature
    }])
   
    prediction = model.predict(input_df)

    return float(prediction[0])
 
    """
    
#---------------create a model dictionary:------------------
models = {
    5: May,
    6: June,
    7: July,
    8: August,
    9: September,
    10: October,
    11: November
}
model_r2 = {
    5: 0.96413,
    6: 0.96339,
    7: 0.96148,
    8: 0.96073,
    9: 0.95871,
    10: 0.96010,
    11: 0.96496,
}
#-------------------------------Rainfall and Temperature Columns------------------------------------
rainfall_columns = {
         5: ["May_Rainfall"],

        6: ["May_Rainfall", "June_Rainfall"],

            7: [
        "May_Rainfall",
        "June_Rainfall",
        "July_Rainfall"
            ],

        8: [
        "May_Rainfall",
        "June_Rainfall",
        "July_Rainfall",
        "Aug_Rainfall"
        ],

        9: [
        "May_Rainfall",
        "June_Rainfall",
        "July_Rainfall",
        "Aug_Rainfall",
        "Sept_Rainfall"
        ],

        10: [
        "May_Rainfall",
        "June_Rainfall",
        "July_Rainfall",
        "Aug_Rainfall",
        "Sept_Rainfall",
        "Oct_Rainfall"
        ],

        11: [
        "May_Rainfall",
        "June_Rainfall",
        "July_Rainfall",
        "Aug_Rainfall",
        "Sept_Rainfall",
        "Oct_Rainfall",
        "Nov_Rainfall"
        ]
    }


temperature_columns = {
        5: ["temp_may"],

        6: [
        "temp_may",
        "temp_jun"
        ],

        7: [
        "temp_may",
        "temp_jun",
        "temp_jul"
        ],

        8: [
        "temp_may",
        "temp_jun",
        "temp_jul",
        "temp_aug"
        ],

        9: [
        "temp_may",
        "temp_jun",
        "temp_jul",
        "temp_aug",
        "temp_sep"
        ],

        10: [
        "temp_may",
        "temp_jun",
        "temp_jul",
        "temp_aug",
        "temp_sep",
        "temp_oct"
        ],

        11: [
        "temp_may",
        "temp_jun",
        "temp_jul",
        "temp_aug",
        "temp_sep",
        "temp_oct",
        "temp_nov"
        ]
    }
    
#-------------------------Prediction Function---------------------------------------
def make_prediction(data):

    month = data.month

    # Select corresponding model
    if month not in models:
        raise ValueError(
            f"No model available for month {month}"
        )

    model = models[month]

    # Basic input
    input_data = {
        "village": data.village,
        "soil_type": data.soil_type,
        "variety_type": data.variety_type,
    
    }

    # Rainfall name mapping
    rainfall_name = {
        "May_Rainfall": "May",
        "June_Rainfall": "June",
        "July_Rainfall": "July",
        "Aug_Rainfall": "August",
        "Sept_Rainfall": "September",
        "Oct_Rainfall": "October",
        "Nov_Rainfall": "November",
    }

    # Add rainfall values
    for column in rainfall_columns[month]:

        flutter_name = rainfall_name[column]

        input_data[column] = data.rainfall.get(
            flutter_name,
            0.0
        )

    # Temperature name mapping
    temperature_name = {
        "temp_may": "May",
        "temp_jun": "June",
        "temp_jul": "July",
        "temp_aug": "August",
        "temp_sep": "September",
        "temp_oct": "October",
        "temp_nov": "November",
    }

    # Add temperature values
    for column in temperature_columns[month]:

        flutter_name = temperature_name[column]

        input_data[column] = data.temperature.get(
            flutter_name,
            0.0
        )

    # Create DataFrame
    X = pd.DataFrame([input_data])

    print("\n========== MODEL INPUT ==========")
    print(X)
    print("=================================")

    # Predict
    prediction = model.predict(X)

    predicted_yield = float(prediction[0])
    r2 = model_r2[month]

    print("Predicted Yield:", predicted_yield)

    return {
        "month": month,
        "predicted_yield": predicted_yield,
        "model_r2":r2
    }
